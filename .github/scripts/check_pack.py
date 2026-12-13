#!/usr/bin/env python3
"""Check a packwiz pack: download and hash-check every file, then boot a dedicated server.

  check_pack.py java-version <pack-dir>
      Print the Java major version the pack's Minecraft version needs.
  check_pack.py check <pack-dir> <work-dir> [--no-boot]
      Download every file the index lists and verify its hash. Then build a
      server from the server-side files (datapacks go into world/datapacks),
      start it on a flat world, and stop it once it reports "Done".

Uses only the Python standard library.
"""
import hashlib
import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import threading
import time
import tomllib
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = "minecraft-modpacks-ci/1.0"
BOOT_TIMEOUT = 900
IDLE_TIMEOUT = 180
STOP_TIMEOUT = 180
# Lines after which vanilla never reaches "Done" (mod threads can keep the JVM alive).
FATAL = ("Failed to load datapacks, can't proceed with server load",
         "Failed to start the minecraft server",
         "Encountered an unexpected exception",
         "Incompatible mods found!")


def fetch(url, attempts=4):
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:
            if i == attempts - 1:
                raise RuntimeError(f"{url}: {e}") from e
            time.sleep(2 ** (i + 1))


def fetch_json(url):
    return json.loads(fetch(url))


def load_toml(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def digest(data, fmt):
    if fmt not in hashlib.algorithms_available:
        raise RuntimeError(f"unsupported hash-format {fmt!r}")
    return hashlib.new(fmt, data).hexdigest()


def minecraft_version(pack):
    return load_toml(pack / "pack.toml")["versions"]["minecraft"]


def version_json(mc):
    manifest = fetch_json("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json")
    for v in manifest["versions"]:
        if v["id"] == mc:
            return fetch_json(v["url"])
    raise RuntimeError(f"Minecraft {mc} is not in Mojang's version manifest")


def annotate(kind, msg):
    print(f"::{kind}::{msg}" if os.environ.get("GITHUB_ACTIONS") else f"{kind.upper()}: {msg}", flush=True)


def check_index(pack):
    """Verify pack.toml -> index.toml -> local file hashes. Returns metafile entries."""
    meta = load_toml(pack / "pack.toml")
    idx = meta["index"]
    raw = (pack / idx["file"]).read_bytes()
    if digest(raw, idx["hash-format"]) != idx["hash"]:
        raise RuntimeError("index.toml hash does not match pack.toml; run `packwiz refresh`")
    index = tomllib.loads(raw.decode())
    fmt = index["hash-format"]
    entries, errors = [], []
    for f in index["files"]:
        path = pack / f["file"]
        if not path.is_file():
            errors.append(f"{f['file']}: listed in index.toml but missing")
            continue
        if digest(path.read_bytes(), f.get("hash-format", fmt)) != f["hash"]:
            errors.append(f"{f['file']}: hash does not match index.toml; run `packwiz refresh`")
            continue
        entries.append(f)
    for e in errors:
        annotate("error", e)
    if errors:
        raise SystemExit(1)
    return meta, entries


def download_all(pack, entries, cache):
    """Download every metafile's target and check its hash. Returns a list of files."""
    cache.mkdir(parents=True, exist_ok=True)
    files, jobs = [], []
    for f in entries:
        rel = pathlib.PurePosixPath(f["file"])
        if not f.get("metafile"):
            files.append({"rel": rel, "side": "both", "src": pack / rel, "name": rel.name})
            continue
        m = load_toml(pack / rel)
        dl = m["download"]
        if dl.get("mode", "url") != "url" or "url" not in dl:
            raise RuntimeError(f"{rel}: download mode {dl.get('mode')!r} is not supported")
        item = {"rel": rel.parent / m["filename"], "side": m.get("side", "both"),
                "name": m.get("name", m["filename"]), "url": dl["url"],
                "fmt": dl["hash-format"], "hash": dl["hash"], "src": cache / f"{dl['hash'][:32]}-{m['filename']}"}
        files.append(item)
        jobs.append(item)

    def get(item):
        if item["src"].is_file() and digest(item["src"].read_bytes(), item["fmt"]) == item["hash"]:
            return None
        try:
            data = fetch(item["url"])
        except RuntimeError as e:
            return f"{item['name']}: download failed: {e}"
        got = digest(data, item["fmt"])
        if got != item["hash"]:
            return f"{item['name']}: {item['fmt']} mismatch for {item['url']} (expected {item['hash'][:16]}…, got {got[:16]}…)"
        item["src"].write_bytes(data)
        return None

    with ThreadPoolExecutor(8) as ex:
        errors = [e for e in ex.map(get, jobs) if e]
    for e in errors:
        annotate("error", e)
    if errors:
        raise SystemExit(1)
    print(f"Verified {len(jobs)} downloads and {len(files) - len(jobs)} bundled files.", flush=True)
    return files


def build_server(meta, files, server):
    if server.exists():
        shutil.rmtree(server)
    server.mkdir(parents=True)
    dp_folder = meta.get("options", {}).get("datapack-folder")
    counts = {}
    for f in files:
        if f["side"] == "client" or (f["rel"].suffix == ".md" and len(f["rel"].parts) == 1):
            continue
        top = f["rel"].parts[0]
        if dp_folder and top == dp_folder:
            dest = server / "world" / "datapacks" / pathlib.PurePosixPath(*f["rel"].parts[1:])
        elif top in ("resourcepacks", "shaderpacks"):
            continue
        else:
            dest = server / f["rel"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f["src"], dest)
        counts[top] = counts.get(top, 0) + 1
    print("Server files: " + ", ".join(f"{n} {k}" for k, n in sorted(counts.items())), flush=True)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def boot(meta, server):
    mc, loader = meta["versions"]["minecraft"], meta["versions"]["fabric"]
    installer = next(i["version"] for i in fetch_json("https://meta.fabricmc.net/v2/versions/installer") if i["stable"])
    (server / "fabric-server.jar").write_bytes(
        fetch(f"https://meta.fabricmc.net/v2/versions/loader/{mc}/{loader}/{installer}/server/jar"))
    (server / "eula.txt").write_text("eula=true\n")
    (server / "server.properties").write_text("\n".join([
        "level-name=world", "level-type=minecraft\\:flat", "online-mode=false",
        f"server-port={free_port()}", "server-ip=127.0.0.1", "enable-query=false",
        "enable-rcon=false", "spawn-protection=0", "sync-chunk-writes=false", ""]))
    java = os.path.join(os.environ["JAVA_HOME"], "bin", "java") if os.environ.get("JAVA_HOME") else "java"
    cmd = [java, "-Xms1G", "-Xmx4G", "-jar", "fabric-server.jar", "nogui"]
    print(f"Booting Minecraft {mc} with Fabric Loader {loader} (installer {installer})", flush=True)
    proc = subprocess.Popen(cmd, cwd=server, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, bufsize=1)
    log, done, fatal = [], threading.Event(), []
    last = [time.monotonic()]

    def reader():
        for line in proc.stdout:
            log.append(line.rstrip("\n"))
            last[0] = time.monotonic()
            if not done.is_set() and any(f in line for f in FATAL):
                fatal.append(line.strip())
            if "]: Done (" in line and not done.is_set():
                done.set()
                proc.stdin.write("stop\n")
                proc.stdin.flush()

    t = threading.Thread(target=reader, daemon=True)
    t.start()
    start = time.monotonic()
    while (proc.poll() is None and not done.is_set() and not fatal
           and time.monotonic() - start < BOOT_TIMEOUT and time.monotonic() - last[0] < IDLE_TIMEOUT):
        time.sleep(1)
    if fatal:
        time.sleep(3)  # let the stack trace finish printing
    if done.is_set():
        try:
            proc.wait(STOP_TIMEOUT)
        except subprocess.TimeoutExpired:
            proc.kill()
            annotate("error", f"server reached Done but did not stop within {STOP_TIMEOUT}s")
    elif proc.poll() is None:
        proc.kill()
    t.join(10)
    (server.parent / "server.log").write_text("\n".join(log) + "\n")

    for line in log:
        if "/ERROR]" in line or ("Mixin apply" in line and "failed" in line):
            annotate("warning", line[:300])
    loaded = next((l for l in log if "Loading " in l and " mods:" in l), None)
    if loaded:
        print(loaded.split("]: ", 1)[-1], flush=True)
    if not done.is_set() or proc.returncode != 0:
        print("\n".join(log[-150:]))
        for crash in sorted((server / "crash-reports").glob("*.txt")) if (server / "crash-reports").exists() else []:
            print(f"--- {crash.name}\n{crash.read_text()[:8000]}")
        bad = sorted({l.split("from pack ", 1)[1].split(":")[0] for l in log if "Failed to parse" in l and "from pack " in l})
        for b in bad:
            annotate("error", f"Datapack failed to load: {b.removeprefix('file/')}")
        why = (fatal[0].split("]: ", 1)[-1] if fatal else "did not reach Done") if not done.is_set() \
            else f"exited with code {proc.returncode}"
        annotate("error", f"Dedicated server {why} after {time.monotonic() - start:.0f}s")
        raise SystemExit(1)
    print(f"Server reached Done and stopped cleanly in {time.monotonic() - start:.0f}s.", flush=True)


def main(argv):
    if len(argv) >= 2 and argv[0] == "java-version":
        print(version_json(minecraft_version(pathlib.Path(argv[1])))["javaVersion"]["majorVersion"])
        return
    if len(argv) >= 3 and argv[0] == "check":
        pack, work = pathlib.Path(argv[1]).resolve(), pathlib.Path(argv[2]).resolve()
        meta, entries = check_index(pack)
        files = download_all(pack, entries, work / "cache")
        if "--no-boot" not in argv:
            build_server(meta, files, work / "server")
            boot(meta, work / "server")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
