# Advanced Modular Calculator

This project is a sophisticated, modular calculator application built with Python. It features a command-line REPL interface and integrates several advanced software design patterns, persistent data management with `pandas`, and full test automation with GitHub Actions to enforce 100% test coverage.

## ✨ Features

- **REPL Interface**: A continuous Read-Eval-Print Loop for interactive use.
- **Advanced Operations**: Supports Addition (`+`), Subtraction (`-`), Multiplication (`*`), Division (`/`), Power (`**`), and Root (`sqrt`).
- **Command-Based UI**: Includes commands like `help`, `history`, `clear`, `undo`, `redo`, `save`, `load`, and `exit`.
- **Persistent History**: Calculation history is automatically saved to and loaded from a CSV file using `pandas`.
- **100% Test Coverage**: Fully tested with `pytest`, with coverage enforced by a GitHub Actions CI pipeline.

## 🏛️ Design Patterns Implemented

- **Strategy Pattern**: Arithmetic operations are implemented as interchangeable strategies.
- **Factory Pattern**: An `OperationFactory` creates operation objects based on user input.
- **Observer Pattern**: An `AutoSaveObserver` is notified to save the history when it changes.
- **Memento Pattern**: The application's state can be saved and restored, enabling `undo` and `redo`.
- **Facade Pattern**: The `CalculatorREPL` class provides a simple interface to the application's complex subsystems.

## 🚀 Getting Started

### Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
    cd <your-repo-name>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

To start the calculator's interactive shell, run:
```bash
python3 main.py
