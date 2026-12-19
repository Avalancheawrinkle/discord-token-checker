# Discord token format checker

Check lines in a local UTF-8 file for a three-part token shape and get counts of matches and nonmatches. This is useful when reviewing candidate strings without printing them.

Requires Python 3.11 or later. No third-party packages are required.

Create `candidates.txt`:

```text
abc.def.ghi
not-a-token
```

Run:

```console
python discord_token_check.py --input candidates.txt
```

```text
checked=2 format_matches=1 invalid=1
```

## Input format

The file contains one candidate per line. Blank lines, including lines containing only whitespace, are ignored. A match has exactly three nonempty dot-separated parts, with each part containing only ASCII letters, digits, underscores, or hyphens. Characters are case-sensitive, and surrounding whitespace on a candidate line prevents a match.

The counts describe format only; they do not establish whether a value is a real or active token. The checker reads the local file and prints counts, not candidate values.

<!-- last-checked: 2026-12-19 -->
