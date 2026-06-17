# Hangman Python

A simple command-line Hangman game implemented in Python. This repository uses a `src/` layout so the package logic is separated from project metadata.

## Project structure

- `README.md` - project documentation.
- `.gitignore` - files to exclude from version control.
- `src/hangman_python/` - package containing game logic and static data.
  - `__init__.py` - package exports.
  - `__main__.py` - enables `python -m hangman_python` execution.
  - `game.py` - core Hangman game logic, state, and CLI loop.
  - `art.py` - ASCII art for the game logo and hangman stages.
  - `words.py` - word list used for selecting the secret word.

## How to run

From the repository root:

```bash
PYTHONPATH=src python -m hangman_python
```

Or from the `src/` directory:

```bash
cd src
python -m hangman_python
```

On Windows PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
python -m hangman_python
```

## How it works

- The game chooses a random word from `src/hangman_python/words.py`.
- The player guesses letters one at a time until they either reveal the full word or lose all lives.
- The program prints the current masked word, remaining lives, and hangman stage after each guess.

## Notes

- No external dependencies are required; the game runs on standard Python 3.
- You can extend this project by adding tests, a scoring system, or a better word source.
