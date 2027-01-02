---
id: signature-matches-text
title: Signed text
severity: high
applies_to: all
status: active
source: convention
---
## Rule
Ask for a signature only on finished text, and do not act on a signature whose text has changed.

## Why
A person who signs a version that is already superseded has approved text they did not read.

## Instead
When you ask for a signature, give the file, the line and the version to sign, and follow "The version signed" in `docs/process/REVIEW_CYCLE.md`. Never write the signature yourself.

## Enforce
- review: a signature request names the file, the line and the version
