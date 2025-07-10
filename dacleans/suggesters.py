import pandas as pd

class CorrectionSuggester:
    def __init__(self, df):
        self.df = df

    def suggest_imputations(self):
        imputations = {}
        for col in self.df.columns:
            if self.df[col].isnull().any():
                if pd.api.types.is_numeric_dtype(self.df[col]):
                    imputations[col] = self.df[col].mean()
                else:
                    imputations[col] = self.df[col].mode().iloc[0] if not self.df[col].mode().empty else None
        return imputations

    def suggest_outlier_handling(self):
        # Placeholder for outlier handling suggestions
        return {} 