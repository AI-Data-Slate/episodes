# EP18 lab: the numbers behind the pictures

Four small programs recompute the triangles, the two eggs, the grid that loses rows, the climbing totals, the strong formula and the landing. The first needs only Python, the other three use [PARI](https://pari.math.u-bordeaux.fr/) through `cypari`.

```bash
cd ep18-openai-bsd/lab

# triangles, eggs and the grid
python3 exact.py

# the totals that climb with the rank, and their slopes
uv run --with cypari==2.5.7 python climb.py

# both sides of the strong formula
uv run --with cypari==2.5.7 python formula.py

# the function around s = 1
uv run --with cypari==2.5.7 python landing.py
```

The `.json` files hold the results, and the pictures show these numbers. Each program computes its file again and stops with an error at any difference. Add `--write` to save a new result instead.

None of this checks OpenAI's proof. It checks the numbers in our pictures. The machine checks of the proof are [Andrew Sutherland's](https://math.mit.edu/~drew/openai-bsd/).
