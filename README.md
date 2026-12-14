# Log Analyzer — Python CLI Diagnostics & Reporting Tool

[![Python 3.12](https://shields.io)](https://python.org)
[![PCAP Certified](https://shields.io)](https://pythoninstitute.org)
[![Standard Library](https://shields.io)](https://python.org)

> **Capstone Project — Python Institute PCAP-31-03 (Certified Associate in Python Programming)**  
> *Author:* Raphael Komander | *Focus:* Object-Oriented Design, Decorators, Custom Exceptions, Regex Parsing & JSON Audit Reporting

---

## 1. Executive Summary
**Log Analyzer** is a lightweight, zero-dependency command-line diagnostics utility built in Python 3.12 to parse multi-service log files (`auth_service.log`, `server_01.log`), classify severity levels, aggregate recurring failure patterns, and export structured JSON audit reports (`audit_report.json`).

* **Pure Python 3.12 Standard Library:** Built with zero external third-party packages (`re`, `pathlib`, `dataclasses`, `collections`, `json`, `functools`).
* **Modular OOP Architecture:** Separates domain models, custom exceptions, execution decorators, and parsing/aggregation engines inside a clean Python package (`pcap_log_analyzer`).

---

## 2. Repository Architecture
```text
log_analyzer/
├── pcap_log_analyzer/
│   ├── analyzer/
│   │   ├── __init__.py           # Package exports
│   │   ├── decorators.py         # Timing / audit logging decorators
│   │   ├── engine.py             # Core regex parsing & aggregation engine
│   │   ├── exceptions.py         # Domain-specific custom exception hierarchy
│   │   └── models.py             # Structured log-entry & report dataclasses
│   ├── output/
│   │   └── audit_report.json     # Generated structured diagnostic audit report
│   ├── raw_logs/
│   │   ├── auth_service.log      # Sample authentication service logs
│   │   └── server_01.log         # Sample server infrastructure logs
│   ├── __init__.py
│   ├── analyse.py                # Standalone analysis helper
│   ├── generate_mock_logs.py     # Synthetic multi-service log generator
│   └── main.py                   # CLI entry point
├── .gitignore
├── README.md                     # Project documentation
└── slides.pdf                    # Presentation deck (PDF)
```

---

## 3. Core Engineering Concepts Demonstrated (PCAP Scope)
1. **Object-Oriented Programming (OOP):** Encapsulated log records (`models.py`), modular parsing/reporting engine (`engine.py`), and clean package interfaces (`__init__.py`).
2. **Custom Exceptions & Defensive Error Handling:** Dedicated exception hierarchy (`exceptions.py`) for malformed log entries, missing source directories, and invalid report states.
3. **Function Decorators & Closures:** Reusable decorators (`decorators.py`) for execution instrumentation and audit telemetry.
4. **Regular Expressions & JSON Serialization:** Compiled regex patterns (`re`) to extract structured fields from raw `.log` streams and serialize aggregated diagnostics into `output/audit_report.json`.

---

## 4. Quickstart
```bash
# 1. Clone via SSH
git clone git@github.com:RaphaelKomander/log_analyzer.git
cd log_analyzer

# 2. (Optional) Generate fresh synthetic log files in pcap_log_analyzer/raw_logs/
python -m pcap_log_analyzer.generate_mock_logs

# 3. Run the log analysis pipeline and export audit_report.json
python -m pcap_log_analyzer.main
```
