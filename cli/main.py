import argparse
import pandas as pd
from dacleans.core import DaCleaner


def main():
    parser = argparse.ArgumentParser(description='DaClean: Smart Data Cleaner')
    parser.add_argument('input', help='Input CSV file')
    parser.add_argument('--dry-run', action='store_true', help='Simulate cleaning without modifying data')
    parser.add_argument('--report', help='Output HTML report file')
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    cleaner = DaCleaner(df, dry_run=args.dry_run)
    before = df.copy()
    issues = cleaner.detect_issues()
    suggestions = cleaner.suggest_corrections()
    after = cleaner.apply_corrections()
    cleaner.standardize()
    # Set up reporting
    cleaner.reporter.set_before(before)
    cleaner.reporter.set_after(after)
    cleaner.reporter.set_issues(issues)
    cleaner.reporter.set_corrections(suggestions)
    report_html = cleaner.report(output_html=args.report)
    print('Cleaning complete.')
    if args.report:
        print(f'Report written to {args.report}')
    print('--- Logs ---')
    for log in cleaner.get_logs():
        print(log)

if __name__ == '__main__':
    main() 