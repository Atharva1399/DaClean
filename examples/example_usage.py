import pandas as pd
from dacleans.core import DaCleaner

data = {'A': [1, 2, None, 4], 'B': [5, None, 7, 8]}
df = pd.DataFrame(data)

cleaner = DaCleaner(df)
cleaner.detect_issues()
cleaner.suggest_corrections()
cleaner.apply_corrections()
cleaner.report() 