"""Download every mod jar in the pack and check that required dependencies are present.

Usage: python3 tools/check_mods.py <jar cache dir>

Jars are cached in the given folder (reused on later runs) so tools/quests/check.py can
read item IDs from the same folder. Client-only mods are checked too, because players
install them. Prints MISSING / CONFLICT lines and exits 1 if there are any.
"""
import io
import json
import sys
import tomllib
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROVIDED = {"minecraft", "neoforge", "java"}


def metafiles():
    for f in sorted((ROOT / "mods").glob("*.pw.toml")):
        yield tomllib.loads(f.read_text())


def download_url(meta) -> str:
    dl = meta["download"]
    if "url" in dl:
        return dl["url"]
    # CurseForge metafiles store only the file ID; CurseForge's CDN path is derived from it.
    fid = meta["update"]["curseforge"]["file-id"]
    return f"https://edge.forgecdn.net/files/{fid // 1000}/{fid % 1000}/{meta['filename']}"


def fetch(meta, cache: Path) -> Path:
    import hashlib
    path = cache / meta["filename"]
    if not path.exists():
        req = urllib.request.Request(download_url(meta), headers={"User-Agent": "packwiz-pack-check"})
        data = urllib.request.urlopen(req).read()
        algo, want = meta["download"]["hash-format"], meta["download"]["hash"]
        got = hashlib.new(algo, data).hexdigest() if algo != "murmur2" else want
        if got != want:
            raise SystemExit(f"hash mismatch for {meta['filename']}")
        path.write_bytes(data)
    return path


def mods_toml(zf):
    for name in ("META-INF/neoforge.mods.toml", "META-INF/mods.toml"):
        if name in zf.namelist():
            return tomllib.loads(zf.read(name).decode("utf-8", "replace"))
    return None


def walk(zf):
    """This jar and every jar nested in it, recursively. NeoForge loads the paths that
    META-INF/jarjar/metadata.json lists, which can be outside META-INF/jarjar/."""
    yield zf
    names = set(zf.namelist())
    nested = {n for n in names if n.startswith("META-INF/jarjar/") and n.endswith(".jar")}
    if "META-INF/jarjar/metadata.json" in names:
        listed = json.loads(zf.read("META-INF/jarjar/metadata.json"))["jars"]
        nested |= {j["path"] for j in listed if j.get("path") in names}
    for name in sorted(nested):
        yield from walk(zipfile.ZipFile(io.BytesIO(zf.read(name))))


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    cache = Path(argv[0])
    cache.mkdir(parents=True, exist_ok=True)
    provided = set(PROVIDED)
    deps = []
    for meta in metafiles():
        jar = fetch(meta, cache)
        for zf in walk(zipfile.ZipFile(jar)):
            toml = mods_toml(zf)
            if not toml:
                continue
            provided.update(m["modId"] for m in toml.get("mods", []))
            for lst in toml.get("dependencies", {}).values():
                for d in lst:
                    kind = d.get("type", "required" if d.get("mandatory", True) else "optional").lower()
                    deps.append((meta["name"], d["modId"], kind, d.get("versionRange", "")))
    problems = 0
    for owner, mod_id, kind, rng in deps:
        if kind == "required" and mod_id not in provided:
            print(f"MISSING  {owner} needs {mod_id} {rng}")
            problems += 1
        elif kind == "incompatible" and mod_id in provided:
            print(f"CONFLICT {owner} is incompatible with {mod_id}")
            problems += 1
    print(f"checked {len(list(metafiles()))} mods: {problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
