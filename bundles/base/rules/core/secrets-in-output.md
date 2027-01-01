---
id: secrets-in-output
title: Secrets in command output
severity: high
applies_to: all
status: active
source: incident
---
## Rule
When you read logs, environment files or configuration files, show only lines or names you list in advance, or a count, or for a `.env*` file the names the helper `python3 .manifold/env_names.py <file>` prints; never filter out what looks secret, and never print a value to prove it exists.

## Why
A filter that removes what looks secret misses whatever it did not expect, and a value once shown stays in the transcript and in logs.

## Instead
Name the lines or keys you need before you run the command and select only those, or count them. To check that a variable is set, list its name, not its value.

## Enforce
- hook: .manifold/hooks/guard.py (shell reads of `.env*` files only)
