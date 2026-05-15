## vimhelp2md.py

Converts a vim help format file to Markdown. Usage:

```
python3 vimhelp2md.py <input_file> [output_file]
```

If `output_file` is omitted, the result is printed to stdout.

Conversion rules applied:

- **Horizontal rules** — 5 or more dashes or `=` signs become `---` (consecutive rules collapse into one). The first non-empty line following the rule becomes a `##` heading; a trailing `~` on that line is stripped.
- **Tilde headings** — a line ending with `~` that does not follow a horizontal rule gets a `---` inserted before it in the output, then appears as a `##` heading with the `~` stripped.
- **All-caps headings** — lines consisting only of uppercase letters and spaces (e.g. `CEILING AND FLOOR`) become `###` headings in title case.
- **Bullet points** — lines starting with `- ` are joined with any following indented continuation lines into a single line.
- **Code blocks** — a line ending with `>` opens a fenced code block (` ``` `). Leading blank lines inside the block are skipped. The block closes on a lone `<` or a non-indented line (blank lines do not close the block).
- **Vim modeline** — a trailing line whose content (after stripping leading whitespace) starts with `vim:` is removed.

