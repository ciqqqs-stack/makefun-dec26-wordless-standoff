# Wordless Standoff

[![make.fun bounty](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/ciqqqs-stack/makefun-dec26-wordless-standoff/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/ciqqqs-stack/makefun-dec26-wordless-standoff/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

A square 1024×1024 wordless visual-comedy illustration: a round robot
vacuum in a tilted cowboy hat faces down one lone stubborn striped sock
in a western high-noon duel on a living-room rug. The vacuum's side
bristles hover like a gunslinger's hand, dust puffs at its wheels, a
dust-bunny tumbleweed rolls between them, and the sock — bandana tied,
standing upright on its heel — refuses to move, casting a long heroic
shadow in warm window light. No text, captions, or letters anywhere.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

`main.py` (standard library only) validates that the bundled `entry.png`
is a 1024×1024 PNG of at most 1 MiB (1,048,576 bytes) and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

## Test

```sh
python3 -m unittest test_entry -v
```

## License

MIT — see [LICENSE](LICENSE).
