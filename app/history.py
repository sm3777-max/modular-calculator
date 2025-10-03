"""Manages calculation history using pandas and implements an observer for auto-saving."""
import os
import pandas as pd

class HistoryManager:
    """Manages the storage, retrieval, and persistence of calculation history."""
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.history_df = self._load_or_create()

    def _load_or_create(self) -> pd.DataFrame:
        """Loads history from a CSV or creates an empty DataFrame."""
        if os.path.exists(self.file_path):
            return pd.read_csv(self.file_path)
        return pd.DataFrame(columns=['Operand1', 'Operation', 'Operand2', 'Result'])

    def add_record(self, operand1: float, operation: str, operand2: float, result: float):
        """Adds a new calculation record to the history."""
        new_record = pd.DataFrame([{
            'Operand1': operand1,
            'Operation': operation,
            'Operand2': operand2,
            'Result': result
        }])
        self.history_df = pd.concat([self.history_df, new_record], ignore_index=True)

    def save(self):
        """Saves the current history to the CSV file."""
        self.history_df.to_csv(self.file_path, index=False)

    def clear(self):
        """Clears all records from the history."""
        self.history_df = self.history_df.iloc[0:0]

    def get_history(self) -> pd.DataFrame:
        """Returns the current history DataFrame."""
        return self.history_df

class AutoSaveObserver:
    """Observer that automatically saves history when updated."""
    def update(self, history_manager: HistoryManager):
        """Callback to save history."""
        history_manager.save()