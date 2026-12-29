# LeetCode Agent Guidelines

When working on `python/` files:
- Add problem URL to the first line: `# https://leetcode.com/problems/...`
- Use type hints for function parameters and return types
- Add docstring explaining the approach and time/space complexity
- Test solution with python interpreter before committing
- Run `uv run ruff check`, `uv run ruff format --check`, and `uv run ty check` on modified files
- Use shared `ty` overrides for judge-node typing issues in linked-list/tree solutions

When working on `java/solution/` files:
- Add problem URL to the first line: `// https://leetcode.com/problems/...`
- Add JavaDoc for public methods explaining the approach
- Add time/space complexity comments
- Test solution with jshell interpreter before committing

When adding new solutions:
- Run `uv run leetc.py sync` to update `problems.json` and `SOLUTIONS.md`

When writing comments:
- Keep phase, invariant/math, edge-case, and direction comments; skip obvious narration

When suggesting new problems to solve:
- If `study/*.json` exists, check `uv run leetc.py study --unsolved` first
- Look at what has been solved in `problems.json`
- Check for popular problems that are not yet solved
- Consider problems that cover areas that have less coverage
