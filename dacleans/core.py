import pandas as pd
from .logging import DaCleanLogger
from .detectors import IssueDetector
from .suggesters import CorrectionSuggester
from .standardizers import DataStandardizer
from .reporting import ReportGenerator

class DaCleaner:
    def __init__(self, data, dry_run=False):
        if isinstance(data, pd.DataFrame):
            self.df = data.copy()
        else:
            self.df = pd.DataFrame(data)
        self.logger = DaCleanLogger()
        self.issues = {}
        self.suggestions = {}
        self.dry_run = dry_run
        self.corrections_applied = False
        self.standardizer = DataStandardizer(self.df)
        self.detector = IssueDetector(self.df)
        self.suggester = CorrectionSuggester(self.df)
        self.reporter = ReportGenerator(self.df)

    def detect_issues(self):
        self.issues['missing'] = self.detector.detect_missing()
        self.issues['outliers'] = self.detector.detect_outliers()
        self.issues['anomalies'] = self.detector.detect_anomalies()
        self.issues['rare_categories'] = self.detector.detect_rare_categories()
        self.issues['context_inconsistencies'] = self.detector.detect_context_inconsistencies()
        self.logger.log(f"Detected issues: {self.issues}")
        return self.issues

    def suggest_corrections(self):
        self.suggestions['imputations'] = self.suggester.suggest_imputations()
        # Add more suggestion logic as needed
        self.logger.log(f"Suggested corrections: {self.suggestions}")
        return self.suggestions

    def apply_corrections(self):
        if self.dry_run:
            self.logger.log("Dry run: corrections not applied.")
            return self.df
        # Example: apply imputations
        imputations = self.suggestions.get('imputations', {})
        for col, value in imputations.items():
            self.df[col] = self.df[col].fillna(value)
            self.logger.log(f"Imputed missing values in {col} with {value}")
        self.corrections_applied = True
        return self.df

    def standardize(self):
        self.standardizer.standardize()
        self.logger.log("Standardization applied.")

    def report(self, output_html=None):
        report_html = self.reporter.generate_report()
        if output_html:
            with open(output_html, 'w') as f:
                f.write(report_html)
            self.logger.log(f"Report written to {output_html}")
        return report_html

    def get_logs(self):
        return self.logger.logs 