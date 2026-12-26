# EP18 lab: the numbers behind the pictures

Three small programs recompute the triangles, the two eggs, the grid that loses rows, the strong formula and the landing. The first needs only Python, the other two use [PARI](https://pari.math.u-bordeaux.fr/) through `cypari`.

```bash
cd ep18-openai-bsd/lab

# triangles, eggs and the grid
python3 exact.py

# both sides of the strong formula
uv run --with cypari python formula.py

# the function around s = 1
uv run --with cypari python landing.py
```

Each program writes its results to the `.json` file of the same name. Those files are here too, and the pictures show the same numbers. A program stops with an error if a number from the episode does not come out, so running it is the test.

None of this checks OpenAI's proof. It checks that our pictures are right. The machine checks of the proof are [Andrew Sutherland's](https://math.mit.edu/~drew/openai-bsd/).
