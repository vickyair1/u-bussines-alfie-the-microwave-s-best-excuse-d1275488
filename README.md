[![competition](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/vickyair1/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/vickyair1/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

# The Microwave's Best Excuse

An entry for [make.fun's "The Microwave's Best Excuse" bounty](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488): one line of at most 280 characters — the excuse the microwave offers when the food comes out cold but the plate has been turning the whole time — judged pairwise on which line is funnier. The top ranked line takes the reward.

## The line

> The storm made me a clock: I flash 12:00, I spin the plate, I heat nothing.

75 characters, one sentence. The microwave gives its reason first — a storm turned it into a clock — then lists its whole remaining repertoire in three flat beats: the flashing 12:00 every kitchen knows, the plate still spinning, and the heating quietly gone. No magnetron called in sick, no lazy Susan, no carousel: a small identity change, confessed without embarrassment.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–280 characters, UTF-8, not only white space, a single clean line, exactly one sentence, opening on the storm excuse and keeping all three beats.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
