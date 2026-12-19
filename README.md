# betterDisplay

**Make your Python console output more beautiful!**

`betterDisplay` is a lightweight Python package that provides customizable, colored console messages using simple functions.

Display success, warning, error, and information messages with clean, colorful formatting.

## Installation

Install the latest version using pip:

```bash
pip install betterDisplay
```

## Usage

Import the package:

```python
from betterDisplay import display
```

### Success message

```python
display.d_success("Operation completed successfully!")
```

### Warning message

```python
display.d_warning("This action requires attention!")
```

### Error message

```python
display.d_error("Something went wrong!")
```

### Information message

```python
display.d_info("Here is some useful information.")
```

## Output examples

- 🟢 `[SUCCESS]` Operation completed successfully!
- 🟠 `[WARNING]` This action requires attention!
- 🔴 `[ERROR]` Something went wrong!
- 🔵 `[INFO]` Here is some useful information.

- ![alt text](/src/images/displayExample.png)

## Available functions

| Function          | Description                              |
| ----------------- | ---------------------------------------- |
| `d_success(text)` | Displays a success message in green.     |
| `d_warning(text)` | Displays a warning message in orange.    |
| `d_error(text)`   | Displays an error message in red.        |
| `d_info(text)`    | Displays an information message in blue. |

## Requirements

- Python 3.9 or higher
- No external dependencies required.

## Updating

To install the latest published version:

```bash
pip install --upgrade betterDisplay
```

## License

This project is licensed under the MIT License.

## Author

**SimplyWanderer**

---

_betterDisplay — Simple, colorful, and better console output._
