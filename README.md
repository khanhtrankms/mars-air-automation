## Introduction
This is a demonstration for the Python Automation Project to cover the automation testing for Mars Air Website.

## Project Structure
```
mars-air-automation/
├── pyproject.toml           # Tool & Pytest Config
├── requirements.txt         # Dependencies
├── .env.local               # Local configurations
├── .env.prod                # Production configurations
├── utils/
│   ├── config.py            # .env Loader
│   ├── logger.py            # File & Console Logger
├── pages/
│   ├── base_page.py         # The BasePage class
│   ├── mars_air_page.py
│   └── search_results_page.py
├── tests/
│   ├── conftest.py          # Browser/Context setup & teardown
│   ├── test_search_flow.py  # Search Flow Tests
│   └── test_promo_code.py   # Promo Code Tests
└── logs/                    # Auto-generated runtime logs
```

## Execution and Reporting

### Installation
```bash
pip install -r requirements.txt
```

```bash
python -m playwright install
```

### Run
```bash
pytest
```

```bash
pytest -m smoke --browser chromium
```
