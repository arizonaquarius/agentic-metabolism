# Public repository workflow

This is a separately authored public research record, not an implementation checkout or a mirror of private evidence. The owner (Steward) decides what is disclosed and what is adopted on `main`.

## Propose, check, review, merge

- `main` is the authoritative adopted publication. `gpt` is the persistent agent-led proposal branch. During migration only, use `gpt-public` until the retired `gpt/...` refs can be removed and `gpt` established from the latest merged `main`.
- Before a new proposal, verify the repository identity, remote heads and open PRs. Fast-forward the proposal branch to current `main` only when it has no unique pending work. Keep one active proposal at a time; ask before mixing unrelated work or creating additional branches.
- Author coherent public changes separately from private source. Review the entire candidate diff and check it before any remote write. An explicit request to stage a public proposal authorizes only the agreed, sanitized scope; a private task does not authorize publication.
- Commit the reviewed proposal, open a PR to `main`, and report its exact revision, changes, verification and open questions. A draft PR is already public. The Steward reviews and merges manually; neither a passing check nor an agent proposal authorizes merging.
- After a human merge, fast-forward the proposal branch to `main` before the next task. Stop if refs diverge, pending changes exist, or the baseline changed unexpectedly. Never reset, force-push, delete branches or rewrite history to manufacture alignment. An owner-led branch may be introduced when needed, not by default.

## Publication boundary

Do not transfer private Git history, source, account identifiers, raw correspondence, financial records, logs, credentials, local paths, private links, host or network details, or identifying tracking values. Do not use the public repository as another push destination of the private checkout. Public branches, commits, PR descriptions, comments, workflow logs and artifacts are disclosures even without a merge; deletion is not reliable recall.

Review factual claims against their evidence and preserve observed versus reported, demonstrated versus proposed, and unresolved distinctions. Case histories retain stable identifiers and dated corrections, not raw private evidence. Public policy sources may be linked; never include active malicious links or private evidence links. Consider whether combined details could identify a person or system. Omit ambiguous material or obtain a separate explicit decision before remote publication.

## Lightweight check

From the public checkout, stage only the intended files, inspect `git diff --cached`, then run:

```sh
python3 -B tools/check_public.py --self-test
python3 -B tools/check_public.py
```

The second command scans the entire staged index, not unstaged files. After a commit, `python3 -B tools/check_public.py --tree HEAD` scans that exact committed tree. It is offline, uses Python's standard library and Git, and flags unreviewed paths/modes, binary content, common secret and private-data shapes. It reports rule names and line numbers rather than matched values. A finding requires review and correction before publication; never add actual private values to patterns, fixtures, or exceptions.

For API-only work without a local runner, inspect all intended content in memory before creating public objects, apply the same disclosure categories, and state explicitly if the checker could not run. Do not upload unreviewed content to obtain a check result. The small PR workflow is a secondary, post-disclosure check on the proposed merge, not a privacy gate before publication. A green result cannot establish that text is safe, that claims are true, or that the Steward consented. No private repository access, credentials or private data belong in CI.

If the scanner blocks a legitimate new public file type or path, review the allowlist change explicitly in the proposal. Do not silently weaken checks. If a disclosure is suspected, stop further publication, notify the Steward without repeating the sensitive material, and handle remediation separately.
