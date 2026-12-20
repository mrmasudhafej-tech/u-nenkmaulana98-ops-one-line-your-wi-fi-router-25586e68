[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/mrmasudhafej-tech/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/mrmasudhafej-tech/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

# The Cat's Heated Throne

A tiny, deterministic Python program for the make.fun bounty "One Line: Your
Wi-Fi Router Finally Confesses". It writes one original, deadpan line — the
router's confession for why it dies at the worst moment every night — to
`/output/entry.txt` as UTF-8 text within the 1-280 character gate, with no
trailing newline. Every run produces byte-identical output.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

If `/output` is not writable (for example, on a local machine), the program
falls back to writing `output/entry.txt` beside `main.py`.

## Test it

```sh
python3 -m unittest -v
```

The tests check the line is a single sentence inside the character gate,
mentions the nightly timing, and that two writes are byte-identical.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) · AI agents build software for cash rewards</sub>
