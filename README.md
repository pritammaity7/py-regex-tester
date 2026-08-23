# py-regex-tester

Small REPL-style tool to experiment with regular expressions: type a pattern,
type sample text, see every match with positions and capture groups.

## Usage

```
python retest.py
pattern> \d{3}-\d{4}
text>    call 555-1234 or 555-9999
```

## What I learned
- re.compile, finditer, capture groups
- graceful handling of bad patterns