# Commit-Buddy agent skill

The [Commit-Buddy skill](commit-buddy/SKILL.md) is a standalone, read-only companion to the Python CLI. It needs a skills-compatible host with authorized Git access or a sanitized diff supplied by the user. No extra AI provider, Python package, or marketplace tool is required. The host model's own data handling still applies.

Import the whole `commit-buddy` directory, retaining its `references/` subdirectory. Ask:

- "Use Commit-Buddy to suggest a message for my staged changes."
- "Review my staged changes and propose atomic commit groups."
- "Regenerate the commit suggestion."

The skill does not create Git commits. Use Git or the separate CLI after reviewing the proposal. For marketplace packaging, include `SKILL.md`, `references/planning.md` and the repository MIT `LICENSE` at their corresponding archive paths. Verify marketplace-specific requirements before submitting.

## Acceptance and benchmark

Use the [evaluation protocol](evaluation.md) with disposable repositories containing invented data. Run each case against the same host/model with and without the skill. Verify HEAD, index contents and working tree are unchanged before and after the skill run. The fixtures and structural tests do not establish agent compatibility; record real host results separately.
