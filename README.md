# DaClean: Its the Next-Gen Smart Data Cleaner for Python

[![Python](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/)  
*Automate, explain, and supercharge your data cleaning workflows!*

---

## Overview

**DaClean** is an intelligent, extensible, and user-friendly Python package designed to automate and supercharge your data cleaning workflows. Whether you’re a data scientist, analyst, or developer, DaClean helps you prepare high-quality data with confidence and transparency.

---

## Features
- **Intelligent Issue Detection:** Missing values, outliers, rare categories, and context-aware inconsistencies using ML/statistical profiling.
- **Automated Correction Suggestions:** Data-driven, explainable fixes (e.g., imputation strategies) with preview/approval workflows.
- **Data Type & Context Awareness:** Infers types, units, and semantic meaning; standardizes formats (dates, currencies, etc.).
- **Interactive & Visual Reporting:** Generates before/after HTML reports and dashboards for full transparency.
- **Custom Rule Integration:** Plug in your own cleaning rules or domain logic.
- **Pipeline Integration:** Works with Pandas, and is designed for future Dask/Spark support.
- **Explainability & Logging:** Every change is logged and reversible (undo/redo, dry-run mode).
- **Performance:** Optimized for large datasets and parallel processing.

---

## Installation

```bash
pip install -e .
```

---

## Quickstart

### CLI Usage

```bash
python cli/main.py your_data.csv --report report.html
```
- Add `--dry-run` to simulate cleaning without modifying your data.
- The HTML report will summarize detected issues and cleaning actions.

### Python API Usage

```python
import pandas as pd
from dacleans.core import DaCleaner

df = pd.read_csv('your_data.csv')
cleaner = DaCleaner(df)
cleaner.detect_issues()
cleaner.suggest_corrections()
cleaner.apply_corrections()
cleaner.standardize()
print(cleaner.report())
```

---

## Example

See [`examples/example_usage.py`](examples/example_usage.py) for a full example.

---

## Contributing

Contributions are welcome! Please open issues or pull requests for new features, bug fixes, or documentation improvements.

1. Fork the repo and clone it.
2. Create a new branch for your feature or fix.
3. Add tests for new features.
4. Open a pull request describing your changes.

---

## License

[MIT](LICENSE) 
