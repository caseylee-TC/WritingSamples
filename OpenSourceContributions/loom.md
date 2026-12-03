# [Loom](https://github.com/ClickHouse/loom)

I added a Python call example for the `code.bisect_candidates` operation to the docs of Loom, ClickHouse's memory and code-index service for AI agents. I also noted the PR history it needs and that its score ranks candidates without proving a cause.

## The issue

**Issue:** [Code history and PRs: the code.bisect_candidates section has no call example](https://github.com/ClickHouse/loom/issues/633)

- Loom is ClickHouse's open-source memory and code-index service for AI agents. Its docs describe each operation, including `code.bisect_candidates`, which ranks the merged pull requests an engineer should investigate first for a bug.
- The "Bisect candidates" section of the history page listed the operation's inputs but showed no call. The neighbouring `code.pr_check` section had a Python example.
- The maintainers asked for one example modelled on the `code.pr_check` one, using a good and bad version window and `symbols`, and printing each candidate's PR number and score.
- They also wanted a note beside it saying the operation needs PR history loaded and that the score ranks candidates without proving a cause.

## The audience

Developers and operators who use Loom's code index to triage regressions. They read the page to learn how to call the operation and what its results mean.

## Deliverable

1. A Python example for `code.bisect_candidates` in `docs/features/code-index/history-and-prs.md`, using `bad_version`, `good_version` and `symbols`, and printing each candidate's `pr_number` and `score`.
2. A lead-in paragraph that explains the version window and links to the first-index steps.
3. A paragraph after review that says the version window needs a tracker whose PR records carry `minor_version` (linked to the record contract), and that with PR history alone the operation reads the last `LOOM_CODE_BISECT_HISTORY_DAYS` (90 by default).
4. A closing note that the score ranks candidates and does not prove a cause.

## Action plan

1. I read the issue and its comments, then `CONTRIBUTING.md` and the pull request template.
2. I posted a comment claiming the issue, with my planned approach, three questions and the defaults I would use if no one replied.
3. I set up Ubuntu on WSL2 on Windows, forked the repository, cloned it and created a branch from the upstream main branch.
4. I installed the project with `uv` on Python 3.12 and ran the baseline checks before changing anything.
5. I checked the field names against `docs/reference/operations/code.md` and the input and output models in the code.
6. I drafted the example and its paragraphs, using Claude to help, and checked each line myself.
7. I ran `make format-check`, `make lint`, `make typecheck`, the doc-link and public-copy tests, the reference check and `mkdocs build --strict`, and viewed the rendered page.
8. I committed with a sign-off, pushed the branch and opened the pull request from the template.
9. I answered the maintainer's review. I checked their point against `bisect_scan.py` with a throwaway test, rewrote the paragraph, and re-ran the checks.
10. I applied the maintainer's wording fix for `minor_version`, pushed again and updated the pull request description and screenshot.

## Skills applied

- GitHub: I read a contributing guide and a pull request template and followed them, including signed-off commits.
- Linux/Ubuntu: I set up a Linux toolchain from scratch on Windows and matched the project's pinned versions.
- Claude: I used Claude to trace a documentation claim back to the code that makes it true, wrote a small throwaway test to check a reviewer's point, and kept it out of the pull request. I checked the Claude's draft line by line, and disclosed AI assistance in the pull request.
- Doc-as-Code:  I responded to review feedback with evidence and fixed the text twice without opening a new pull request.

## Result

- **Pull request:** [#669](https://github.com/ClickHouse/loom/pull/669), merged
- **Live page:** [Code history and PRs: Bisect candidates](https://clickhouse.github.io/loom/features/code-index/history-and-prs/#bisect-candidates-codebisect_candidates)

## Challenges

- I had no Linux setup. I had to install Ubuntu on WSL2, work with Python 3.12 instead of the system's 3.14, and fix a missing formatter and a Node.js tool that was leaking in from Windows.
- The type check first reported 26 errors because optional packages were missing. I resolved them by syncing the project with the `code` extra, as CI does. I also stopped the full local unit-test run when its workers kept crashing, said so in the pull request, and relied on CI for it.
- A maintainer found that my first sentence was wrong. With PR history and no tracker, the version window does not bound the scan. I confirmed it in the code and with a test, then corrected the text.
- A CI job about mixed-version servers failed on my docs-only change. I reported it on the pull request without changing anything, and it passed on the next run.

## Lessons learned

- A docs example is a claim about how the software behaves, so I should check it against the code and not only against the reference page.
- A reviewer's suggested wording can contain its own error, so I checked it against the source before applying it.
- I should say plainly what I did not test, such as running the example against a live server.