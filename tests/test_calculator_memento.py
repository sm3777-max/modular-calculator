import pandas as pd
from app.calculator_memento import Memento, Caretaker

class MockOriginator:
    def __init__(self, state):
        self._state = state
    
    def save_state(self):
        return Memento(self._state)
        
    def restore_state(self, memento):
        self._state = memento.get_state()
        
    def set_state(self, state):
        self._state = state

def test_memento():
    df = pd.DataFrame({'a': [1]})
    memento = Memento(df)
    retrieved_df = memento.get_state()
    pd.testing.assert_frame_equal(df, retrieved_df)
    # Ensure it's a copy
    df.loc[0, 'a'] = 2
    assert retrieved_df.loc[0, 'a'] == 1

def test_caretaker_undo_redo():
    originator = MockOriginator(pd.DataFrame())
    caretaker = Caretaker(originator)

    # State 1 (empty)
    caretaker.backup()
    
    # State 2
    df1 = pd.DataFrame({'a': [1]})
    originator.set_state(df1)
    caretaker.backup()
    
    # State 3
    df2 = pd.DataFrame({'a': [1, 2]})
    originator.set_state(df2)
    caretaker.backup()

    # Undo to state 2
    caretaker.undo()
    pd.testing.assert_frame_equal(originator._state, df1)
    
    # Undo to state 1
    caretaker.undo()
    assert originator._state.empty
    
    # Try to undo further (should do nothing)
    caretaker.undo()
    assert originator._state.empty

    # Redo to state 2
    caretaker.redo()
    pd.testing.assert_frame_equal(originator._state, df1)
    
    # Redo to state 3
    caretaker.redo()
    pd.testing.assert_frame_equal(originator._state, df2)

    # Try to redo further (should do nothing)
    caretaker.redo()
    pd.testing.assert_frame_equal(originator._state, df2)

def test_caretaker_backup_clears_redo_history():
    originator = MockOriginator(pd.DataFrame())
    caretaker = Caretaker(originator)
    caretaker.backup() # State 1
    originator.set_state(pd.DataFrame({'a': [1]}))
    caretaker.backup() # State 2
    caretaker.undo() # Back to State 1
    
    # New action from State 1 should erase State 2 history
    originator.set_state(pd.DataFrame({'b': [3]})) # New State 3
    caretaker.backup()
    
    # Try to redo - should be nothing to redo
    caretaker.redo()
    pd.testing.assert_frame_equal(originator._state, pd.DataFrame({'b': [3]}))