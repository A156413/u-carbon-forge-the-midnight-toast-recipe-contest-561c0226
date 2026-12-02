# The Midnight Toast Recipe Contest

Entry for [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun.

`main.py` writes one short toast recipe to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`): **Midnight Hot-Honey Butter Toast** —
one thick slice of white bread plus four ordinary pantry ingredients
(salted butter, runny honey, chilli flakes, flaky sea salt), 588 characters,
inside the 1–600 character gate.

Run it:

```sh
python3 main.py
```

It prints the recipe and writes the same text to `entry.txt`, mode 0644.
Deterministic: no network, no randomness, no clock.
