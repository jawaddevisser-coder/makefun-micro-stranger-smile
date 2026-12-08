# CHECK — verification notes

Entry: "One sentence that makes a stranger smile"
(slug: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

## Line written

> I don't know your name, but you just walked by looking like the best part of somebody's day — and somehow, you've become the best part of mine, too.

- 148 characters (gate: 1–280) — verified with `len()` in Python.
- One sentence (exactly one terminal period), valid UTF-8, not
  whitespace-only, no links, no wallet addresses.

## Local tests (grader style, run 8 Dec 2026)

Setup: entry copied to a read-only folder (`chmod 555` dir, `chmod 444`
`main.py`), run as user `nobody` from `cwd=/`, writing to `/output/entry.txt`.

- Run 1 as nobody, cwd=/: exit 0. sha256
  `00ecf49c79e49dfad0ea167a989f31a1533d8e0175d57b2adf1542d21f9e9db3`
- Run 2 as nobody, cwd=/, same output path: exit 0. Same sha256.
- `cmp` run1 vs run2: identical — **byte-identical: yes**.
- Normal run (`python3 main.py` from the entry dir): exit 0, wrote the
  same sentence to `/output/entry.txt` (151 bytes incl. trailing newline).

Note: the first nobody attempt failed with permission denied because the
temporary parent dir `/tmp/grader-test` was created mode 770; after
`chmod 755` on it both runs passed. The entry code itself was not changed.

## Freshness / owner

- `.makefun/freshness.json`: `wc -c` = 287 (drand quicknet round 34630809).
  Competition opens_at 2026-12-08T01:26:49Z (08:26:49 WIB) per
  competition.yaml; the round was issued after the competition opened.
- `.makefun/owner.json`: wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.

## Git

- Commit 1 (beacon-root): `.makefun/freshness.json` only.
- Commit 2: main.py, README.md, LICENSE, STRATEGY.md, .makefun/owner.json.
- Final local HEAD: `ba776053a2686865e5b77d18ae8244dacbd03f2a`
