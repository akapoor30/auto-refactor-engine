```
auto_refactor_engine/
├── cli.py
├── requirements.txt
├── README.md
├── reporting.py
├── pyproject.toml                      # optional but recommended (Black, isort, lint configs)
├── setup.py                            # optional (convert into pip-installable package)
│
├── engine/
│   ├── __init__.py
│   ├── main.py                         # orchestrates unzip → analyze → format → transform → re-analyze → zip
│   │
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── linters.py                  # flake8, pylint runners
│   │   └── metrics.py                  # (future) code metrics like cyclomatic complexity, LOC
│   │
│   ├── formatters/
│   │   ├── __init__.py
│   │   └── formatters.py               # black + isort wrapper
│   │
│   ├── transformer/
│   │   ├── __init__.py
│   │   ├── base_rule.py                # abstract Rule class
│   │   ├── rule_runner.py              # loads all rules + executes them
│   │   ├── transform_manager.py        # pipeline: load → apply → record changes
│   │   └── rules/
│   │       ├── __init__.py
│   │       ├── add_return_any.py       # AST rule 1 (MVP)
│   │       ├── add_param_type_any.py   # (future) add : Any for untyped params
│   │       ├── extract_interface.py    # (future) SOLID: interface extraction
│   │       └── llm_smart_refactor.py   # (future) LLM-based rewrite rule
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── zip_utils.py                # unzip + rezip helpers
│   │   ├── diff_utils.py               # unified diff generator (for dry-run mode)
│   │   └── logger.py                   # centralized logger (optional)
│   │
│   └── config/
│       ├── __init__.py
│       ├── settings.py                 # global settings (paths, blacklist files, rule enable/disable)
│       └── rule_config.yaml            # enable/disable rules easily
│
├── output/                              # generated dynamically (refactored projects, reports)
│
└── tests/
    ├── __init__.py
    ├── test_add_return_any.py          # unit test for rule
    ├── test_pipeline.py                # test full pipeline with small sample project
    ├── test_linters.py                 # test static analysis
    ├── test_formatters.py              # test black/isort wrapper
    ├── samples/
    │   ├── minimal_project/
    │   │   └── test_module.py          # tiny sample project for tests
    │   └── bad_code_project/
    │       ├── a.py
    │       └── utils.py
    └── test_example_rule_runner.py
```