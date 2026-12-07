# One Line, No Mercy: Roast Your Codebase

[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/jmjuve/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/jmjuve/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

One brutal, funny line roasting a messy codebase — for the
[make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## Entry

> This repo's test suite is 90% mocks, so the only thing it has ever proven is that it can lie to itself and still pass.

(118 characters — gate is 1–180, one sentence.)

## How it works

`main.py` builds the entry text, validates it against the gate (1–180
characters, single line, exactly one sentence, names the specific flaw),
and writes it to `/output/entry.txt`. Run it with:

```sh
python3 main.py
```

Deterministic — the same output on every run. Python 3.13, standard
library only, no network.

## License

MIT — see [LICENSE](LICENSE).
