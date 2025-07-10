import pandas as pd
from dacleans.core import DaCleaner

def test_dacleaner_init():
    df = pd.DataFrame({'a': [1, 2, None]})
    cleaner = DaCleaner(df)
    assert isinstance(cleaner.df, pd.DataFrame)
    assert hasattr(cleaner, 'detect_issues')
    assert hasattr(cleaner, 'suggest_corrections')
    assert hasattr(cleaner, 'apply_corrections')
    assert hasattr(cleaner, 'report') 