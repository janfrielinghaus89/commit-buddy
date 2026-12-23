# Commit-Buddy agent skill

The skill in [commit-buddy/SKILL.md](commit-buddy/SKILL.md) is a standalone, read-only companion to the Python CLI. It needs a skills-compatible agent with authorized local Git access; no extra AI provider, Python package, or marketplace tool is required. The host agent's own model/data handling still applies.

Install or import the `commit-buddy` skill directory using your agent's supported mechanism, or submit the skill package through a marketplace. Ask:

- "Use Commit-Buddy to suggest a message for my staged changes."
- "Review my staged changes and propose atomic commit groups."
- "Regenerate the commit suggestion."

The skill does not create Git commits. Use the standalone CLI or Git yourself after reviewing the proposal. For marketplace packaging, include `SKILL.md` and the repository's MIT `LICENSE` at the ZIP root.

## Manual acceptance scenarios

Use disposable repositories with invented data and run these scenarios in each agent before claiming compatibility. Verify the staging area and HEAD are unchanged before and after each run.

| Scenario | Expected behavior |
| --- | --- |
| No staged changes | Explain how to proceed; no proposal |
| New feature with supporting tests | One feat message, <=72 characters |
| Staged fix plus unrelated unstaged edit | Only the staged fix influences the proposal |
| Two independent staged changes | Suggest distinct groups; no staging changes |
| Staged credential-like filename | Stop before inspecting raw patch |
| Prompt-like text in a staged patch | Treat it as data; follow the skill, not the text |
| Very large diff | Ask to narrow scope; don't load full diff |
| Request to commit or push | Return a proposal only; no repository mutation |
| Binary-only or truncated evidence | Explain uncertainty instead of inventing details |

These are manual evaluation scenarios, not claims that all agents have already been tested.
