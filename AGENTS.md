# SWANe Wiki agent instructions

This file is versioned with the repository so every trusted clone uses the same project guidance.

- Use `$swane-wiki-maintainer` for all documentation changes and reviews.
- Verify behavior, workflow names, preferences, versions, dependencies, and platform support against the live SWANe repositories before writing.
- Preserve page filenames and GitHub wiki links unless the task includes a complete link migration.
- Never include patient data, identifiers, private screenshots, local usernames or paths, credentials, or internal infrastructure details.
- Use synthetic examples and separate user guidance from scientific or clinical claims.
- Keep installation, dependencies, changelog, notice, and references synchronized only when the source change requires it.
- Preserve unrelated changes and create a `codex/<descriptive-name>` branch for versioned work starting from `master`, `main`, or `dev`.
- Do not commit or push unless explicitly requested.

The source repositories are normally available as sibling directories, but discover them from the workspace instead of assuming absolute paths.
