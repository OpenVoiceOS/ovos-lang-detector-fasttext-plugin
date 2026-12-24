# ovos-lang-detector-fasttext-plugin

An OpenVoiceOS language detector. It runs the `facebook/fasttext-language-identification` model and returns language tags.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_lang_detector_fasttext_plugin/__init__.py` | the whole plugin: `FastTextLangDetectPlugin` |
| `ovos_lang_detector_fasttext_plugin/version.py` | the version block that the release workflow writes |
| `pyproject.toml` | dependencies and the `opm.lang.detect` entry point |
| `docs/` | user pages, index in `docs/index.md`, and the script that checks them |
| `.github/workflows/` | calls to shared workflows, most from `OpenVoiceOS/gh-automations` |

## Test and lint

The repository has no test directory, and `build_tests.yml` gives an empty `test_path`.

| Workflow | What it runs |
| :--- | :--- |
| `build_tests.yml` | `uv build`, then an install of the wheel with the `test` extra, on each Python version of its matrix |
| `lint.yml` | `ruff check . --exclude _gh_automations` |
| `opm-check.yml` | installs the package and checks that `ovos-plugin-manager` finds the entry point |
| `license_check.yml` | the license check of the dependencies |
| `pip_audit.yml` | the audit of the dependencies |
| `repo-health.yml` | checks the required files and the version block |
| `release-preview.yml` | shows the version that a merge publishes |

The local equivalents:

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
uvx ruff check .
python3 docs/check_examples.py
```

## Rules

- Open pull requests against `dev`.
- Do not edit `version.py`. The release workflow writes it, and `repo-health.yml` reads it.
- Import `fasttext` and `huggingface_hub` inside `__init__` of the class. When a process loads one language detector, `ovos-plugin-manager` imports the class of every installed language detector.
- After a change of a page, `pyproject.toml` or the plugin, run `python3 docs/check_examples.py`, which compares the pages with the source.
