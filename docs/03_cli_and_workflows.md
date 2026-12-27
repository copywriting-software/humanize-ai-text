# CLI reference, dataset schemas, and workflows

Technical documentation for `humanize-ai-text` (`tools/ai_cliche_scanner.py` and `data/`).

## Running `ai_cliche_scanner.py`

```bash
python3 tools/ai_cliche_scanner.py examples/sample_ai_draft.md
```

Options:
- `file`: Path to .md or .txt file

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_content_platform_pairs.csv` (50 rows): `content_type, platform, primary_ai_tell, platform_constraint, edit_checklist`
- `data/02_ai_writing_tells.csv` (30 rows): `pattern_name, category, quick_fix`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Humanize AI: Text Humanizer](https://chromewebstore.google.com/detail/jgenjjdfnapphnhnpeadfmjfeopffgfk?utm_source=github&utm_medium=docs&utm_campaign=humanize-ai-text) from the Chrome Web Store.