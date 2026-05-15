#!/usr/bin/env python3
"""Convert a vim help format file to Markdown."""

import re
import sys


def convert(text):
    lines = text.splitlines()

    # Remove trailing vim modeline
    if lines and lines[-1].lstrip().startswith('vim:'):
        lines = lines[:-1]
    while lines and lines[-1].strip() == '':
        lines.pop()

    output = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Horizontal rule: 5+ dashes or equals signs
        if re.match(r'^(-{5,}|={5,})$', stripped):
            if output and output[-1] != '':
                output.append('')
            output.append('---')
            output.append('')
            i += 1
            # Skip blank lines and any consecutive horizontal rules
            while i < n:
                if lines[i].strip() == '':
                    i += 1
                elif re.match(r'^(-{5,}|={5,})$', lines[i].strip()):
                    i += 1
                else:
                    break
            # First non-empty, non-rule line after the rule(s) is a level-2 heading
            if i < n:
                heading = lines[i].strip().rstrip('~').strip()
                output.append(f'## {heading}')
                i += 1
            continue

        # Heading with trailing ~: emit a horizontal rule then a level-2 heading
        if stripped.endswith('~'):
            heading = stripped.rstrip('~').strip()
            if output and output[-1] != '':
                output.append('')
            output.append('---')
            output.append('')
            output.append(f'## {heading}')
            i += 1
            continue

        # All-uppercase heading (letters and spaces only)
        if re.match(r'^[A-Z][A-Z ]+$', stripped):
            output.append(f'### {stripped.title()}')
            i += 1
            continue

        # Code block: line ends with >
        if line.rstrip().endswith('>'):
            prefix = line.rstrip()[:-1].rstrip()
            if prefix:
                output.append(prefix)
            output.append('```')
            i += 1
            # Skip leading blank lines before code content begins
            while i < n and lines[i].strip() == '':
                i += 1
            # Collect code lines until lone < or non-indented line
            while i < n:
                code_line = lines[i]
                if code_line.strip() == '<':
                    i += 1
                    break
                elif code_line.strip() != '' and code_line[0] not in (' ', '\t'):
                    break
                output.append(code_line)
                i += 1
            output.append('```')
            continue

        # Bullet point, possibly wrapped across multiple indented lines
        if stripped.startswith('- '):
            bullet = stripped[2:]
            i += 1
            while i < n:
                next_line = lines[i]
                if next_line and next_line[0] in (' ', '\t') and not next_line.strip().startswith('- '):
                    bullet += ' ' + next_line.strip()
                    i += 1
                else:
                    break
            output.append(f'- {bullet}')
            continue

        output.append(line)
        i += 1

    return '\n'.join(output) + '\n'


def main():
    if len(sys.argv) < 2:
        print(f'Usage: {sys.argv[0]} <input_file> [output_file]', file=sys.stderr)
        sys.exit(1)

    with open(sys.argv[1], encoding='utf-8') as f:
        text = f.read()

    result = convert(text)

    if len(sys.argv) >= 3:
        with open(sys.argv[2], 'w', encoding='utf-8') as f:
            f.write(result)
    else:
        print(result, end='')


if __name__ == '__main__':
    main()
