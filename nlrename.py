#!/usr/bin/env python3
"""
nlrename: Natural Language File Renamer
A CLI tool to rename files using natural language commands.

Usage:
  nlrename "all PDFs to lowercase" --dry-run
  nlrename "rename *.txt to *.md" --recursive
  nlrename "prepend '2026-' to all files" --force
"""

import os
import re
import click
from datetime import datetime
from dateutil.relativedelta import relativedelta


@click.command()
@click.argument('command', type=str)
@click.option('--dry-run', is_flag=True, help='Show what would be renamed without making changes.')
@click.option('--recursive', is_flag=True, help='Rename files in subdirectories.')
@click.option('--force', is_flag=True, help='Force rename even if target exists.')
def cli(command, dry_run, recursive, force):
    """Rename files using natural language commands."""
    try:
        # Parse natural language command
        patterns = parse_command(command)
        if not patterns:
            raise ValueError("Could not parse command. Try: 'all PDFs to lowercase'")

        # Rename files
        renamed = 0
        for root, _, files in os.walk('.' if recursive else '.'):
            for file in files:
                old_path = os.path.join(root, file)
                new_name = apply_patterns(file, patterns)
                if new_name and new_name != file:
                    new_path = os.path.join(root, new_name)
                    if dry_run:
                        click.echo(f"[DRY RUN] {old_path} -> {new_path}")
                    else:
                        if not force and os.path.exists(new_path):
                            click.echo(f"Skipping {old_path}: {new_path} already exists (use --force to overwrite)")
                            continue
                        os.rename(old_path, new_path)
                        click.echo(f"Renamed: {old_path} -> {new_path}")
                    renamed += 1

        if not dry_run:
            click.echo(f"Done! Renamed {renamed} files.")
    except Exception as e:
        click.echo(f"Error: {e}", err=True)


def parse_command(command):
    """Parse natural language command into patterns."""
    patterns = []

    # Case transformations
    if 'lowercase' in command:
        patterns.append(('case', 'lower'))
    if 'uppercase' in command:
        patterns.append(('case', 'upper'))
    if 'titlecase' in command:
        patterns.append(('case', 'title'))

    # File extension patterns
    if 'PDFs' in command or 'pdfs' in command:
        patterns.append(('regex', ('\.PDF$', '.pdf', re.IGNORECASE)))

    # Regex patterns
    regex_match = re.search(r'rename (.*?) to (.*?)(?=\s|$)', command)
    if regex_match:
        patterns.append(('regex', (regex_match.group(1), regex_match.group(2))))

    # Prepend/append
    if 'prepend' in command:
        prepend_text = re.search(r'prepend \"(.*?)\"', command)
        if prepend_text:
            patterns.append(('prepend', prepend_text.group(1)))
    if 'append' in command:
        append_text = re.search(r'append \"(.*?)\"', command)
        if append_text:
            patterns.append(('append', append_text.group(1)))

    # Date patterns
    if 'date' in command or 'today' in command:
        patterns.append(('date', datetime.now().strftime('%Y-%m-%d')))

    return patterns


def apply_patterns(filename, patterns):
    """Apply patterns to filename."""
    new_name = filename

    for pattern in patterns:
        if pattern[0] == 'case':
            if pattern[1] == 'lower':
                new_name = new_name.lower()
            elif pattern[1] == 'upper':
                new_name = new_name.upper()
            elif pattern[1] == 'title':
                new_name = new_name.title()
        elif pattern[0] == 'regex':
            old_pattern, new_pattern = pattern[1][0], pattern[1][1]
            flags = 0
            if len(pattern[1]) > 2:
                flags = pattern[1][2]
            new_name = re.sub(old_pattern, new_pattern, new_name, flags=flags)
        elif pattern[0] == 'prepend':
            new_name = pattern[1] + new_name
        elif pattern[0] == 'append':
            new_name = new_name + pattern[1]
        elif pattern[0] == 'date':
            new_name = f"{pattern[1]}_{new_name}"

    return new_name


if __name__ == '__main__':
    cli()