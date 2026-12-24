# Atomic commit planning

Use this reference for review, mixed-change, and commit-plan requests. It is not a general code review; report the cohesion of changes, not their presumed correctness.

## Build a plan

1. List observed staged paths (both names for a rename, as one logical change) and infer a small set of primary intents only from the evidence.
2. Associate each path or identifiable hunk with an intent. Keep implementation, its dependent tests, and necessary configuration or migrations together. A test file can contain independent tests; do not assign it to multiple groups without identifying that the user must split hunks.
3. Determine whether each proposed group stands alone: look for required symbols, imports, contracts, schema changes, and related tests in the available evidence. Mark uncertain dependencies instead of claiming independence. Do not inspect unrelated files or run tests to fill gaps without authorization.
4. Prefer separate groups only when evidence supports distinct purposes. If dependency ordering is clear, explain it; if inseparable or unknown, keep changes together or mark manual review. A rename or binary change may be evidence-limited; never infer content from its filename.
5. Reconcile coverage: every observed staged path must appear in one group, in an explicitly shared-hunk/manual item, or in unresolved evidence. No omitted paths. Never prescribe destructive commands or stage changes.

## Output contract (Markdown)

- **Status:** ok / partial / blocked. "ok" means the available evidence supports the proposal, not that tests passed or the commit will succeed.
- **Source:** verified staged inspection (HEAD or unborn, metadata unchanged at recheck), tentative staged inspection, or supplied evidence; report limitations.
- **Cohesion:** cohesive / mixed / uncertain, with a specific reason.

For each group, give its proposed Conventional Commit subject, observed files or hunk identifiers (no invented line numbers), why the changes belong together, and dependencies or manual actions. List groups in suggested order, or state that order cannot be determined.

- **Unresolved:** missing evidence, binary content, shared hunks, conflicts, possible secrets, or unknown dependencies. Say none observed only when supported.
- **Coverage:** account for each observed staged path and identify any excluded or unresolved paths.
- **Next step:** review the proposal and manually adjust the index if needed. Re-run Commit-Buddy after any index changes.

For a cohesive change, keep this compact; one group is legitimate. In a blocked case, provide the reason and safe next step, not a speculative plan.

## Example (invented evidence)

A new parser option modifies parser.py and test_parser.py; a separate usage typo changes README.md.

- Cohesion: mixed (feature and unrelated documentation).
- Group 1: `feat(parser): add strict parsing option` — parser.py, test_parser.py; implementation and associated tests belong together.
- Group 2: `docs: correct installation typo` — README.md; independent wording fix.
- Unresolved: none observed. No tests were run. Review and stage each group manually.

If README.md also documents the new option in a different hunk, identify that shared file and request manual hunk separation; do not assign the whole file to both groups or promise a safe split.
