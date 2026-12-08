# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com) puzzles, in Python.

## What is here

| Folder | Days solved |
| --- | --- |
| `2015/` | 2 |
| `2018/` | 15 |
| `2023/` | 23 |
| `2024/` | 25 |
| `2025/` | 12 |
| `2026/` | 7 so far; `template.py` is the starting point for each new day |

Each day lives in its own folder (`2026/Day07/day07.py`), usually with both parts of the puzzle in one file.

## Running a solution

```bash
pip install -r requirements.txt
cd 2026/Day07
python3 day07.py
```

The 2026 solutions read the puzzle input from `input.txt` in their own folder. Many older ones (most of 2024) take the input file as an argument: `python3 day07.py input.txt`.

Most days need only the standard library. `requirements.txt` covers NumPy, SymPy, OpenCV and pyperclip (many 2024 days copy the answer to the clipboard); 2018 Day10–11 also need `tqdm` and 2025 Day09 needs `shapely`.

<!-- readme-verified: 2026-12-08 @ 82558c3 -->
