"""Implements the Memento pattern for state management (undo/redo)."""
import pandas as pd

class Memento:
    """Stores a snapshot of the application's state."""
    def __init__(self, state: pd.DataFrame):
        # Use deep copy to ensure the state is independent
        self._state = state.copy(deep=True)

    def get_state(self) -> pd.DataFrame:
        """Returns the stored state."""
        return self._state.copy(deep=True)

class Caretaker:
    """Manages the history of mementos for undo and redo operations."""
    def __init__(self, originator):
        self._mementos: list[Memento] = []
        self._originator = originator
        self._current_index = -1

    def backup(self):
        """Saves the current state of the originator."""
        # Clear any 'redo' history when a new state is saved
        if self._current_index < len(self._mementos) - 1:
            self._mementos = self._mementos[:self._current_index + 1]
        
        self._mementos.append(self._originator.save_state())
        self._current_index += 1

    def undo(self):
        """Restores the originator to a previous state."""
        if self._current_index > 0:
            self._current_index -= 1
            memento = self._mementos[self._current_index]
            self._originator.restore_state(memento)
        else:
            # Optionally handle case where there's nothing to undo
            print("Nothing to undo.")

    def redo(self):
        """Restores the originator to a more recent (undone) state."""
        if self._current_index < len(self._mementos) - 1:
            self._current_index += 1
            memento = self._mementos[self._current_index]
            self._originator.restore_state(memento)
        else:
            # Optionally handle case where there's nothing to redo
            print("Nothing to redo.")