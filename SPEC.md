---
id: data-markdown-table-csv
title: A converter from Markdown tables to CSV
stack: python
priority: 3
status: draft
acceptance:
  - a file with two Markdown tables produces two CSV outputs with correct headers and rows
  - cells containing commas or quotes are quoted per CSV rules; escaped pipes in cells survive as literal pipes
  - separator rows (---) are not emitted as data rows
  - `python3 -m pytest` covers header/row parsing, quoting, escaped pipes and multi-table files
---

## What it is

A CLI that extracts GitHub-flavored Markdown tables from a text file and writes each table as CSV (one file per table, or stdout for the first table). Cell text is trimmed and pipe-escaping is handled.

## Prove

Prove: `python3 -m pytest` passes; include a README section with usage examples.
