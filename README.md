# Python GUI Calculator

A Python-based calculator application that supports basic and advanced arithmetic operations through both a Command-Line Interface (CLI) and a Graphical User Interface (GUI) built using Tkinter.

The project also includes calculation history management using JSON file storage and unit testing for core mathematical operations.

## Features

- **Basic Arithmetic Operations:** Addition, subtraction, multiplication and division.
- **Advanced Operations:** Exponentiation, modulo and square root.
- **Command-Line Interface:** Perform calculations through an interactive terminal.
- **Graphical User Interface:** User-friendly calculator window developed using Tkinter.
- **Calculation History:** Store, view and clear previous calculations.
- **Error Handling:** Handles division by zero, invalid inputs and negative square root values.
- **Unit Testing:** Tests mathematical functions using Python's built-in `unittest` framework.

## Project Structure

```text
Calculator/
│
├── cal.py             # Core mathematical operations
├── cli.py             # Command-line calculator
├── gui_tkinter.py     # Tkinter graphical interface
├── history.py         # Calculation history management
├── test_cal.py        # Unit tests
├── .gitignore         # Git ignored files
├── README.md          # Project documentation
└── history.json       # Local calculation history (generated)
```

## Technologies Used

- Python
- Tkinter
- JSON
- Unittest
- Git and GitHub

## Requirements

- Python 3.10 or later
- Tkinter support for running the graphical interface

No external Python packages are required for the core calculator functionality.

## Installation and Setup

**1. Clone the repository**

```bash
git clone <YOUR_REPOSITORY_URL>
```

**2. Navigate to the project directory**

```bash
cd Calculator
```

**3. Run the Command-Line Interface**

```bash
python cli.py
```

**4. Run the Graphical User Interface**

```bash
python gui_tkinter.py
```

## Supported Operations

| Operation | Symbol / Command |
|---|---|
| Addition | `+` |
| Subtraction | `-` |
| Multiplication | `*` |
| Division | `/` |
| Exponentiation | `**` |
| Modulo | `%` |
| Square Root | `sqrt` |

### CLI Commands

| Command | Description |
|---|---|
| `history` | Display previous calculations |
| `clear` | Clear calculation history |
| `quit` | Exit the calculator |

## Running Tests

The project uses Python's built-in unittest framework.

Run the test file using:

```bash
python -m unittest test_cal.py
```

The tests cover addition, subtraction, multiplication, division, exponentiation, modulo and square root operations, including relevant error conditions.

## Calculation History

Calculation records are stored locally in `history.json`.

The history module provides functionality to:

- Load previous calculations.
- Append new calculation records.
- Save calculation results.
- Clear stored history.

The history file is excluded from Git tracking through `.gitignore`.

## Error Handling

The calculator includes validation for:

- Division by zero.
- Modulo by zero.
- Square root of negative numbers.
- Invalid numerical inputs.

## Author

**K Sai Bharadwaj**

## License

Refer to the repository's LICENSE file for licensing information.
