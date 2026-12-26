# Battery at 12 Percent: The Funniest One-Line Excuse

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/c/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/mihawnk-nft/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/rank.svg)](https://make.fun/c/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/mihawnk-nft/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/reward.svg)](https://make.fun/c/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

Entry for the make.fun bounty **"Battery at 12 Percent: The Funniest
One-Line Excuse"**: a small program that writes one line of at most 140
characters — the battery's excuse for dying at 12 percent — to
`/output/entry.txt`, where a house judge compares entries two at a time
for wit and punchiness.

## The line

> I quit at 12%: you ignored 20%, mocked 15%, then used my flashlight
> to hunt for the charger.

92 of the allowed 140 characters. The excuse is built for the judge
brief: squarely on subject (a battery explaining why it died at 12%),
a three-beat escalation through the warnings every owner ignores
(20%, then 15%), a smug first-person battery voice ("I quit", not "I
died"), and the twist saved for the final word — the owner burned the
last of the charge on the flashlight, hunting for the very charger
that would have saved it. One breath, no padding, no second joke.

## Run it

Pure Python standard library, deterministic, no network, no input:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest test_main -v
```

The test runs the program the way the grader does (`python3 -P -s`) and
checks the gate conditions: valid UTF-8, 1–140 characters, not only
white space, exactly one line, byte-identical across runs.

## License

MIT — see [LICENSE](LICENSE).
