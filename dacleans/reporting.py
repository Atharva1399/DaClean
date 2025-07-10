class ReportGenerator:
    def __init__(self, df):
        self.df = df
        self.before = None
        self.after = None
        self.issues = None
        self.corrections = None

    def set_before(self, before_df):
        self.before = before_df.copy()

    def set_after(self, after_df):
        self.after = after_df.copy()

    def set_issues(self, issues):
        self.issues = issues

    def set_corrections(self, corrections):
        self.corrections = corrections

    def generate_report(self):
        html = '<h1>DaClean Report</h1>'
        if self.issues:
            html += '<h2>Detected Issues</h2><ul>'
            for k, v in self.issues.items():
                html += f'<li><b>{k}:</b> {v}</li>'
            html += '</ul>'
        if self.corrections:
            html += '<h2>Applied Corrections</h2><ul>'
            for k, v in self.corrections.items():
                html += f'<li><b>{k}:</b> {v}</li>'
            html += '</ul>'
        if self.before is not None and self.after is not None:
            html += '<h2>Before Cleaning (head)</h2>'
            html += self.before.head().to_html()
            html += '<h2>After Cleaning (head)</h2>'
            html += self.after.head().to_html()
        return html 