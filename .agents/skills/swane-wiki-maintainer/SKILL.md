---
name: swane-wiki-maintainer
description: Maintain the public SWANe GitHub wiki and synchronize user-facing installation, dependencies, workflows, interface guidance, releases, notices, and references with the live SWANe repositories. Use for documentation changes or reviews in swane.wiki.
---

# SWANe Wiki Maintainer

Keep public documentation accurate, navigable, and aligned with released behavior.

## Verify before writing

- Use the live SWANe code, `README.md`, packaging metadata, dependency detection, preferences, and release history as sources of truth.
- Check the relevant satellite repository when documenting supplemental assets or classifiers.
- Preserve GitHub wiki filenames and links unless the task includes a complete redirect or link-update plan.
- State platform, version, prerequisite, and optional-tool constraints precisely; do not document unimplemented behavior.

## Protect users and data

- Never include patient data, identifiers, private screenshots, real subject paths, credentials, tokens, or internal infrastructure details.
- Use clearly synthetic examples and redact local usernames and paths.
- Separate software guidance from scientific or clinical claims.

## Validate

1. Check Markdown links and page references.
2. Review command snippets against supported platforms.
3. Cross-check workflow names, preferences, dependencies, and versions with the live source.
4. Update changelog, notice, or references only when the source change requires it.

Preserve unrelated work, use a `codex/` branch for versioned changes, and do not commit or push unless explicitly requested.
