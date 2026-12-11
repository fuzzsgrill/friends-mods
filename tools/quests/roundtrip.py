"""Compare the quest files we built with the same files after FTB Quests rewrote them.

Usage: python3 tools/quests/roundtrip.py <built quests dir> <quests dir after a server boot>

FTB Quests re-saves the book when it loads it. If it changed anything beyond formatting
(an ID it rejected, a field it dropped, text moved), the book we ship is not what players
see, so this prints every difference and exits 1.
"""
import re
import sys
from pathlib import Path

_TOKEN = re.compile(r'\s*(?:(?P<str>"(?:[^"\\]|\\.)*")|(?P<punct>[{}\[\]:,])|(?P<atom>[^\s{}\[\]:,"]+))')


def parse(text: str):
    tokens = []
    pos = 0
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m or m.end() == pos:
            if text[pos:].strip() == "":
                break
            raise ValueError(f"cannot parse SNBT at {text[pos:pos + 30]!r}")
        pos = m.end()
        if m.group("str") is not None:
            tokens.append(("str", re.sub(r"\\(.)", r"\1", m.group("str")[1:-1])))
        elif m.group("punct") is not None:
            tokens.append(("p", m.group("punct")))
        elif m.group("atom") is not None:
            tokens.append(("atom", m.group("atom")))
    it = iter(tokens + [("end", None)])
    cur = [next(it)]

    def peek():
        return cur[0]

    def take():
        t = cur[0]
        cur[0] = next(it)
        return t

    def atom(s):
        if s in ("true", "false"):
            return s == "true"
        m = re.fullmatch(r"(-?\d+(?:\.\d+)?(?:[eE]-?\d+)?)([LlDdFfBbSs]?)", s)
        if m:
            num, suf = m.groups()
            return float(num) if ("." in num or suf.lower() in ("d", "f")) else int(num)
        return s

    def value():
        kind, v = take()
        if kind == "p" and v == "{":
            d = {}
            while not (peek() == ("p", "}")):
                if peek() == ("p", ","):
                    take()
                    continue
                k = take()[1]
                assert take() == ("p", ":"), "expected ':'"
                d[k] = value()
            take()
            return d
        if kind == "p" and v == "[":
            lst = []
            while not (peek() == ("p", "]")):
                if peek() == ("p", ","):
                    take()
                    continue
                lst.append(value())
            take()
            return lst
        if kind == "str":
            return v
        if kind == "atom":
            return atom(v)
        raise ValueError(f"unexpected token {v!r}")

    return value()


def diff(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                yield f"{path}.{k}: added by FTB: {b[k]!r}"[:200]
            elif k not in b:
                yield f"{path}.{k}: dropped by FTB (was {a[k]!r})"[:200]
            else:
                yield from diff(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            yield f"{path}: {len(a)} entries built, {len(b)} after FTB"
        for i, (x, y) in enumerate(zip(a, b)):
            yield from diff(x, y, f"{path}[{i}]")
    elif a != b:
        yield f"{path}: built {a!r}, FTB wrote {b!r}"[:200]


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    built, after = Path(argv[0]), Path(argv[1])
    problems = 0
    names = sorted({p.relative_to(built).as_posix() for p in built.rglob("*.snbt")} |
                   {p.relative_to(after).as_posix() for p in after.rglob("*.snbt")})
    for name in names:
        a, b = built / name, after / name
        if not a.exists() or not b.exists():
            print(f"{name}: only in {'FTB output' if not a.exists() else 'built'}")
            problems += 1
            continue
        for d in diff(parse(a.read_text()), parse(b.read_text())):
            print(f"{name}{d}")
            problems += 1
    print(f"compared {len(names)} files: {problems} differences")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
