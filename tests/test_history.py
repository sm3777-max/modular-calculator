import pandas as pd
from app.history import HistoryManager, AutoSaveObserver

def test_history_manager_init_new(tmp_path):
    file_path = tmp_path / "history.csv"
    hm = HistoryManager(file_path)
    assert hm.history_df.empty
    assert list(hm.history_df.columns) == ['Operand1', 'Operation', 'Operand2', 'Result']

def test_history_manager_init_load_existing(tmp_path):
    file_path = tmp_path / "history.csv"
    data = {'Operand1': [1], 'Operation': ['+'], 'Operand2': [2], 'Result': [3]}
    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)
    hm = HistoryManager(file_path)
    pd.testing.assert_frame_equal(hm.history_df, df)

def test_add_record(tmp_path):
    file_path = tmp_path / "history.csv"
    hm = HistoryManager(file_path)
    hm.add_record(5, '*', 2, 10)
    assert len(hm.get_history()) == 1
    assert hm.get_history().iloc[0]['Result'] == 10

def test_save_and_clear(tmp_path):
    file_path = tmp_path / "history.csv"
    hm = HistoryManager(file_path)
    hm.add_record(10, '/', 2, 5)
    hm.save()
    assert file_path.exists()
    
    hm_new = HistoryManager(file_path)
    assert len(hm_new.get_history()) == 1
    
    hm.clear()
    assert hm.get_history().empty

def test_auto_save_observer(tmp_path):
    file_path = tmp_path / "history.csv"
    hm = HistoryManager(file_path)
    observer = AutoSaveObserver()
    hm.add_record(1, '+', 1, 2)
    
    # Manually trigger observer's update
    observer.update(hm)
    
    assert file_path.exists()
    loaded_df = pd.read_csv(file_path)
    assert len(loaded_df) == 1