# [Aegis](https://github.com/antropos17/Aegis)

I wrote a user guide for the **Compare a returned result** control in Aegis, a Windows app that monitors local AI agents. It explains how to import a result and read the **Changes** and **Coverage** sections, and what the comparison cannot check.

## The issue

**Issue:** [docs: explain the returned-result comparison workflow in Local security](https://github.com/antropos17/Aegis/issues/1221)

- Aegis is an open-source Windows desktop app that monitors local AI agents. 
- Its Local security screen already had a **Compare a returned result** control. However, there is no user guide that explained that control. A reader could not tell how to import a result, what the **Changes** and **Coverage** sections meant, or what **Refresh** and **Clear** did. The text also had to keep the feature's limits clear. For example, the comparison reads only the imported file and never checks the real project folder.
- The maintainer asked for a user path covering import, inspecting the before and after changes, refreshing and clearing the retained comparison. 

## The audience

The readers are new users who need to know what the comparison shows and its limitation or implicit implications.

## Deliverable

The scope was three files in `docs/`.
1. A new section, "Compare a returned result", in `docs/LOCAL-SECURITY-UI.md`. It explains the steps, the **Changes** and **Coverage** sections, the limits of the feature and how it differs from Snapshot comparison and External report.
2. A short pointer section in `docs/OBSERVATORY-GUIDED-WORKFLOWS.md`, placed after "Review files".
3. One new row in `docs/README.md` under "Use the desktop", linking to the new section.

## Action plan

1. I forked the repository, cloned it, set the upstream remote and created a branch.
2. I read the Local security screen source to learn each button label and when it is visible or greyed out.
3. I found the technical contract and matched each of the five promises about the feature to a line in it.
4. I compared the feature with two neighboring features to write how it differs.
5. I kept a cheat sheet of exact on-screen labels, plain-language wording and words to avoid.
6. I drafted the Local security section paragraph by paragraph and revised it against the source.
7. I added the pointer section and the index row.
8. I checked the labels against the latest `master`, ran `git diff --check` and opened a pull request.

## Skills applied

- GitHub: Forking, cloning, branching, setting up upstream remote, and submitting a pull request for merging.
- Claude: I used Claude to read unfamiliar interface source code closely enough to find the exact labels and conditions without writing code, traced each claim in my text back to a line in the contract, and review my wording. I disclosed that I used AI assistance in the pull request.
- Doc-as-Code: Editing docs in GitHub.
- Style guidance: I wrote to a project's style rules. Prose over lists, curly quotes, hard-wrapped lines and no serial commas. I wrote about limits precisely, so the text does not suggest a safety verdict the feature cannot give.

## Result

- **Pull request:** [#1235](https://github.com/antropos17/Aegis/pull/1235)
- **Live pages:**
    - [Local security workspace](https://github.com/antropos17/Aegis/blob/master/docs/LOCAL-SECURITY-UI.md#compare-a-returned-result)
    - [Guided Observatory workflows](https://github.com/antropos17/Aegis/blob/master/docs/OBSERVATORY-GUIDED-WORKFLOWS.md#review-files)

## Challenges

- I had to learn how to read the Svelte source and a design contract with AI-assistance.
- It was challenging to document screens and interfaces without installing it.

## Lessons learned

- Need to tool Claude for asking questions instead of guiding on how to read and understand the code.