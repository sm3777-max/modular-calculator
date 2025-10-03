import pytest
from unittest.mock import MagicMock
from app.calculator_repl import CalculatorREPL

@pytest.fixture
def repl(tmp_path, monkeypatch):
    """Fixture to create a CalculatorREPL instance with a mocked config."""
    history_file = tmp_path / "test_history.csv"
    monkeypatch.setenv("HISTORY_FILE_PATH", str(history_file))
    return CalculatorREPL()

def test_repl_exit_command(repl, capsys, monkeypatch):
    monkeypatch.setattr('builtins.input', lambda _: 'exit')
    repl.run()
    captured = capsys.readouterr()
    assert "Goodbye!" in captured.out
    assert not repl.running

def test_repl_help_command(repl, capsys):
    repl._process_input("help")
    captured = capsys.readouterr()
    assert "Available Commands" in captured.out

def test_repl_history_command(repl, capsys):
    repl._process_input("5 + 3") # Add something to history
    repl._process_input("history")
    captured = capsys.readouterr()
    assert "5.0" in captured.out and "+" in captured.out and "8.0" in captured.out

def test_repl_clear_history(repl, capsys):
    repl._process_input("5 + 3")
    repl._process_input("clear")
    captured = capsys.readouterr()
    assert "History cleared" in captured.out
    repl._process_input("history")
    captured = capsys.readouterr()
    assert "History is empty" in captured.out

def test_repl_calculation_success(repl, capsys):
    repl._process_input("10 / 2")
    captured = capsys.readouterr()
    assert "Result: 5.0" in captured.out
    assert len(repl.history_manager.get_history()) == 1

def test_repl_calculation_invalid_input(repl, capsys):
    repl._process_input("10 /")
    captured = capsys.readouterr()
    assert "Error: Invalid format." in captured.out

def test_repl_calculation_division_by_zero(repl, capsys):
    repl._process_input("10 / 0")
    captured = capsys.readouterr()
    assert "Error: Cannot divide by zero." in captured.out

def test_repl_undo_redo(repl, capsys):
    repl._process_input("1 + 1") # History: [1+1=2]
    repl._process_input("2 + 2") # History: [1+1=2, 2+2=4]
    
    repl._process_input("undo") # Back to one entry
    assert len(repl.history_manager.get_history()) == 1
    
    repl._process_input("redo") # Forward to two entries
    assert len(repl.history_manager.get_history()) == 2
    
    repl._process_input("undo")
    repl._process_input("undo") # Back to empty
    assert repl.history_manager.get_history().empty

def test_repl_save_load(repl, capsys, tmp_path):
    # Save
    repl._process_input("1 + 1")
    repl._process_input("save")
    captured = capsys.readouterr()
    assert "History saved." in captured.out
    
    # Clear and verify empty
    repl._process_input("clear")
    assert repl.history_manager.get_history().empty
    
    # Load
    repl._process_input("load")
    captured = capsys.readouterr()
    assert "History loaded." in captured.out
    assert len(repl.history_manager.get_history()) == 1

def test_repl_observer_notify(repl):
    # Mock the observer's update method to track calls
    mock_observer = MagicMock()
    repl.attach(mock_observer)
    repl._process_input("3 * 4")
    # update is called once for the calculation
    assert mock_observer.update.call_count >= 1