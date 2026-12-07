# STATUS — One Line, No Mercy: Roast Your Codebase

Slug: `u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2`
Prize: $2 — closes Mon 2026-12-07 22:50 WIB (deadline 2026-12-07T15:50:00Z).
Status: **BUILT. Waiting for repo-creation delay slot (≥16:40 WIB).**

## Verification
- Kit: downloaded via curl-to-file (dl-kit.py hit IncompleteRead 3× at ~3.4–3.7 MB; curl got full 8,796,904 B); extracted + verified OK (8 files), kit dir `~/workspace/makefun/kits/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2-kit`.
- Competition type: **bundle-upload** — `makefun record` refused cleanly (HTTP 400): "does not take recorded transcripts: its entries upload their transcripts (a bundle or loose files)". Recording-skill snapshot rules do NOT apply; bundle flow applies.
- Gate (competition.yaml + RULES.txt): `/output/entry.txt` UTF-8, **1–180 chars**, one line, one sentence, names a specific flaw. Judge: pairwise, specificity first, then hit/truth, no second sentence, no filler.

## Entry (118 chars, gate 1–180)
> This repo's test suite is 90% mocks, so the only thing it has ever proven is that it can lie to itself and still pass.

## Build
- `makefun init`: clean, anchor `58265e03265f9ee86c69067388d1c7fe1ba6a320`, drand round 34610650, wallet GgPmaWELkC6b9LWAoVq6Jz4Pq24cKpkf3MXgXDyTfDg6.
- `main.py`: ENTRY constant + one-sentence guard + 1–180 validation; `entry.txt` (118 B, chmod 0644); `README.md`: all three badge lines (make.fun / rank / reward, OWNER/REPO form).
- Grader sim ×3 (incl. one run from `/` with absolute path): exit 0, byte-identical. entry.txt sha256 `01d408f3e57b92d7a748759a061896cdea3f7ad0b0ed140b739f6e7c42b47eae`, 119 bytes (118 chars + newline), 1 line.

## Remaining
- Repo create (≥16:40 WIB, rate-limit pacing) → push → About (homepage https://make.fun, topic makefun) → clean `gh repo view` verify → kit check → bundle → submit with --commit + --bundle → verify via clean curl API poll.

$0 spent. Free only.
