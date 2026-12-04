# [Trail · 研迹](https://github.com/ydflow/Trail)

I wrote an English first-pull-request guide for Trail · 研迹, a local-first AI investment research desktop app whose contributing guide was only in Chinese. I translated its rules and PR template, checked them against the project's workflows and included a sample report from a test I ran offline.

## The issue

**Issue:** [[Good first issue] Add an English first-PR guide](https://github.com/ydflow/Trail/issues/90)

- Trail · 研迹 is a local-first AI investment research desktop app. Its documentation is written in Chinese and English.
- The Contributing link in the English README opened a Chinese-only guide, so English-speaking newcomers had no guide to making a first pull request.
- The maintainers wanted a short English guide, linked from `README.en.md`, with one runnable offline test command and a sample test report, a summary of the screenshot rule, links to the full guide and the PR template, and every link checked.

## The audience

English-speaking newcomers who want to make their first contribution to Trail but cannot read the Chinese contributing guide.

## Deliverable

1. `docs/first-pr-guide.md`: an English first-PR guide in seven sections that follow the Chinese contributing guide. It covers choosing and claiming an issue, commit messages, what a PR must contain, screenshots, tests and CI, keeping changes easy to merge, and security. It translates the headings and checkboxes of the PR template.
2. A runnable offline test command (`bun test packages/shared/src/symbol-validation.test.ts`) and a sample test report from my own run, inside the guide.
3. A new row for the guide in the documentation table of `README.en.md`.

## Action plan

1. I read issue #90 and its three acceptance criteria, and checked that it was open and unclaimed.
2. I ran an issue diagnosis with Claude, which studied the repository, estimated the effort and listed the files to change.
3. I read the contributing guide and the PR template, both written in Chinese, to learn the project's rules.
4. I read the `issue-claim.yml` and `pr.yml` workflows to learn how claiming and the PR checks behave.
5. I wrote a claim comment in Chinese with my plan, five questions with default answers and a one-week deadline. The bot assigned the issue to me and the maintainer accepted my defaults.
6. I forked and cloned the repository in Ubuntu on WSL2, installed Bun 1.4.2 and the dependencies, and created a branch.
7. I ran the example test for a baseline (5 passed) and again with my network disconnected (same result).
8. I wrote the guide from a first draft by Claude, following the seven sections of the Chinese contributing guide and translating the PR template headings and checkboxes.
9. I checked the draft against the workflow files and the latest `main`. I corrected the reminder rule, added the link to the Chinese guide, and updated the CI section after the maintainer changed how documentation-only PRs are checked.
10. I copied the file into `docs/`, fixed its file permissions, checked its encoding and added a row to the `README.en.md` documentation table.
11. I made two commits with Chinese messages, pushed the branch to my fork and opened pull request #219 with a Chinese and English description, my real test report and `Closes #90`. I checked the links on the rendered page of my fork before opening it.

## Skills applied

- GitHub: I worked from a fork and a branch, claimed the issue with `/claim`, asked the maintainer questions with default answers, made two focused commits with Chinese messages and opened the pull request from the template.
- Claude: I used Claude to diagnose the issue, draft the claim comment and a first version of the guide, and review my edits against the repository. I ran every command myself, checked the Chinese by reading it, reworked the structure and wording, and decided what to submit.
- Linux/Ubuntu: I worked in Ubuntu on WSL2. I copied the file from Windows, set its permissions with `chmod`, checked its encoding with `file` and added the README row with `sed`.
- Bun: I installed Bun 1.4.2, the version the project's CI uses, installed the dependencies with `bun install`, and ran the example test with `bun test`, including once offline.
- GitHub Actions: I read `issue-claim.yml` and `pr.yml` to document how claiming works (first line only, a 7-day reminder, release after 3 more days) and how documentation-only PRs are checked.
- Doc-as-Code: I wrote the guide in Markdown inside the repository, linked it from the README table, checked the relative links and used a real test run as the sample report.
- Chinese–English translation: I read the Chinese contributing guide and PR template, translated the headings, checkboxes and commit examples, and checked my wording against the Chinese source.

## Result

- **Pull request:** [#219](https://github.com/ydflow/Trail/pull/219), merged by the maintainer
- **Live page:** [First pull request guide](https://github.com/ydflow/Trail/blob/main/docs/first-pr-guide.md)

## Challenges

- The project's rules were in Chinese. I read them myself and used Claude only for draft translations, which I checked against the source.
- The rules changed while I was working. The maintainer updated the contributing guide and `pr.yml` so documentation-only PRs still start the checks workflow. My draft said the checks did not run, so I corrected the guide before opening the PR.
- Part of what a newcomer needs, such as claiming and reminders, lives in the bot's code, not in the contributing guide. I got the reminder rule wrong at first, then fixed it against the workflow file and labeled the bot details separately from the written rules.
- A file copied from my Windows Downloads folder arrived marked as executable. I removed that setting before committing so the PR would not change the file mode.

## Lessons learned

- A project can change its rules within days, so I check the live repository again just before I open a pull request.
- A guide that summarizes another document should say which statements come from the document and which come from other places, such as automation.
- Asking the maintainer a few clear questions with default answers got a one-line approval and saved a round of rework.