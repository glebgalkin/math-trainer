# Math Trainer

A simple CLI math trainer that generates arithmetic questions by difficulty level.

## Requirements
- Python 3.8+

## Quickstart
Run the trainer at the default level:
```bash
python main.py
```

Run at a specific difficulty level:
```bash
python main.py --level 2
# or
python main.py -lvl 2
```

## CLI
- -lvl, --level — difficulty level (default: 2)

## Project layout
- main.py — entrypoint
- app/
  - engine.py — core loop & input handling
  - value_provider.py — generate/normalize operands and operators
  - random_number.py — random ranges for operands

## Notes
- Subtraction and division operands are normalized to avoid negative results and non-integer quotients.
- Adjust levels and ranges in app/random_number.py.

## Development
- Debug in VS Code using .vscode/launch.json
- Tests (if present) can be run with your preferred test runner (pytest/unittest)