# GarbleDave

A tiny, dependency-free Python utility for reversible character rotation.

GarbleDave rotates lowercase letters, uppercase letters, and digits forward by one position. It leaves spaces, punctuation, accented characters, emoji, and all other characters unchanged.

**This is lightweight obfuscation, not encryption. Do not use it to protect passwords, secrets, or confidential information.**

## Installation

```bash
python -m pip install garbledave_package
```

## Quick start

The original interface remains supported:

```python
from garbledave_package.garbledave import garbledave

cipher = garbledave()
encoded = cipher.garbleit("Hello World 123")
decoded = cipher.ungarbleit(encoded)

print(encoded)  # Ifmmp Xpsme 234
print(decoded)  # Hello World 123
```

You can also import either class directly from the package:

```python
from garbledave_package import GarbleDave, garbledave

cipher = GarbleDave()
print(cipher.garbleit("abc XYZ 789"))  # bcd YZA 890
```

The original lowercase `garbledave` class name and both method names are retained for backward compatibility. `GarbleDave` is an additional alias.

## Character mapping

| Input | Output |
|---|---|
| `a` through `y` | Next lowercase letter |
| `z` | `a` |
| `A` through `Y` | Next uppercase letter |
| `Z` | `A` |
| `0` through `8` | Next digit |
| `9` | `0` |
| Everything else | Unchanged |

The reverse operation applies the inverse mapping.

## Development and tests

The test suite uses Python's built-in `unittest` module; no test framework is required.

Run from the repository root.

**Windows PowerShell:**

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

**Linux / macOS:**

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

GNU General Public License v3.0. See [LICENSE](LICENSE).
