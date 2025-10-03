"""
The main Read-Eval-Print Loop (REPL) for the calculator.
This class acts as a Facade, simplifying interactions with various subsystems.
It also serves as the Subject for the Observer pattern and the Originator for the Memento pattern.
"""
import pandas as pd
from app.calculation import Calculation
from app.calculator_config import load_config
from app.calculator_memento import Caretaker, Memento
from app.exceptions import CalculatorError
from app.history import AutoSaveObserver, HistoryManager
from app.input_validators import validate_calculation_input
from app.operations import OperationFactory

class CalculatorREPL:
    """Manages the calculator's interactive command-line interface."""

    def __init__(self):
        config = load_config()
        self.history_manager = HistoryManager(config["HISTORY_FILE_PATH"])
        self.caretaker = Caretaker(self)
        self._observers = []
        self.attach(AutoSaveObserver())
        self.running = True
        
        # Initial backup of empty state
        self.caretaker.backup()

        self.commands = {
            "exit": self._exit,
            "help": self._help,
            "history": self._history,
            "clear": self._clear_history,
            "undo": self._undo,
            "redo": self._redo,
            "save": self._save_history,
            "load": self._load_history
        }

    # Memento Originator Methods
    def save_state(self) -> Memento:
        """Saves the current history state into a memento."""
        return Memento(self.history_manager.get_history())

    def restore_state(self, memento: Memento):
        """Restores the history state from a memento."""
        self.history_manager.history_df = memento.get_state()
        print("State restored.")
        self.notify()

    # Observer Subject Methods
    def attach(self, observer):
        """Attaches an observer to the subject."""
        self._observers.append(observer)

    def detach(self, observer):
        """Detaches an observer from the subject."""
        self._observers.remove(observer)

    def notify(self):
        """Notifies all observers about an event."""
        for observer in self._observers:
            observer.update(self.history_manager)

    def _execute_calculation(self, parts: list[str]):
        """Executes a calculation and updates history."""
        try:
            # LBYL: Move validation inside the try block
            validate_calculation_input(parts)
            
            a, operator_str, b = parts[0], parts[1], parts[2]
            a_float, b_float = float(a), float(b)
            
            operation = OperationFactory.create_operation(operator_str)
            calculation = Calculation(a_float, b_float, operation)
            result = calculation.get_result()
            
            print(f"Result: {result}")
            self.history_manager.add_record(a_float, operator_str, b_float, result)
            self.caretaker.backup() # Save state after a successful operation
            self.notify() # Notify observers (e.g., to auto-save)

        except (ValueError, CalculatorError) as e:
            print(f"Error: {e}")

    def run(self):
        """Starts the read-eval-print loop."""
        print("Welcome to the Advanced Calculator!")
        self._help()
        while self.running:
            try:
                user_input = input(">>> ").strip().lower()
                if not user_input:
                    continue
                self._process_input(user_input)
            except KeyboardInterrupt: # pragma: no cover
                print("\nExiting calculator.")
                self.running = False
            except EOFError: # pragma: no cover
                print("\nExiting calculator.")
                self.running = False

    def _process_input(self, user_input: str):
        """Processes user input as either a command or a calculation."""
        parts = user_input.split()
        command = parts[0]

        if command in self.commands:
            self.commands[command]()
        else:
            self._execute_calculation(parts)
            
    def _exit(self):
        """Exits the calculator."""
        print("Goodbye!")
        self.running = False

    def _help(self):
        """Displays help information."""
        print("\nAvailable Commands:")
        print("  <num> <op> <num> - Perform a calculation (e.g., 5 + 3)")
        print("  Operators: +, -, *, /, ** (power), sqrt (root, e.g., 27 sqrt 3)")
        print("  history           - Show calculation history")
        print("  clear             - Clear calculation history")
        print("  undo              - Undo the last operation")
        print("  redo              - Redo the last undone operation")
        print("  save              - Manually save history to file")
        print("  load              - Manually load history from file")
        print("  help              - Show this help message")
        print("  exit              - Exit the application\n")

    def _history(self):
        """Displays the calculation history."""
        history_df = self.history_manager.get_history()
        if history_df.empty:
            print("History is empty.")
        else:
            print("\nCalculation History:")
            print(history_df.to_string(index=False))

    def _clear_history(self):
        """Clears the history."""
        self.history_manager.clear()
        self.caretaker.backup() # Save the cleared state
        # self.notify() # This line is correctly commented out
        print("History cleared.")

    def _undo(self):
        """Undoes the last state change."""
        self.caretaker.undo()

    def _redo(self):
        """Redoes the last undone state change."""
        self.caretaker.redo()

    def _save_history(self):
        """Manually saves history to file."""
        self.history_manager.save()
        print("History saved.")
        
    def _load_history(self):
        """Manually loads history from file."""
        self.history_manager.history_df = self.history_manager._load_or_create()
        self.caretaker.backup() # Save the newly loaded state
        print("History loaded.")
