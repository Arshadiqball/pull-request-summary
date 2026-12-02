# Pull Request Summary

Summarize a pull request from the diff. You get the files, a summary line, and a test plan.

People look this up as `ai pull request summary github` when they want source code they can run, read, and change.

## Features

- Files come from the diff headers.
- The summary counts files and added lines.
- The test plan names the test files.
- A diff with no files is rejected.

## Quick start

```bash
python pull_request_summary.py
python test_pull_request_summary.py
```

## Example

```python
from pull_request_summary import summary
print(summary("diff --git a/app.py b/app.py\n+++ b/app.py\n+x = 1\n")["summary"])
```

## How it fits together

summary() reads a unified diff. Put the result in the pull request body.

## Limits

The test plan only mentions test files that appear in the diff.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
