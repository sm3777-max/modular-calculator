"""Main entry point for the calculator application."""
from app.calculator_repl import CalculatorREPL

def main(): # pragma: no cover
    """Initializes and runs the calculator REPL."""
    repl = CalculatorREPL()
    repl.run()

if __name__ == "__main__": # pragma: no cover
    main()
