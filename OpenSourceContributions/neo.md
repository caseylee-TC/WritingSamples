# [Neo.mjs](https://github.com/neomjs/neo)

I added a section about the grid's header command menu to the Grids guide of Neo.mjs, a JavaScript application engine. The section explains how to turn the menu on, change its commands and use it alongside the value filter menu. It includes a live preview that readers can click and a link to a fuller example. I wrote it with Claude's help, then edited and checked the work.

## The issue

**Issue:** [Document and live-preview Grid headerMenu in Grids guide](https://github.com/neomjs/neo/issues/23664)

- Neo.mjs includes a data grid, and the grid had recently gained a header command menu and a Columns button, turned on with a setting called `headerMenu`.
- The Grids guide did not mention `headerMenu`, so developers could not learn from it how to turn the menu on or change it.
- The maintainers wanted a concise section covering the default commands, how to remove, reorder and add them, and how the menu works with `columnMenu`.
- They also wanted a runnable live preview with no console errors, and names that match the source code.

## The audience

Developers building data grids with Neo.mjs who want to let their users sort, hide and restore columns, or add their own commands.

## Deliverable

1. A new "Header Command Menu" section in `learn/guides/datahandling/Grids.md`.
2. An explanation of how to turn the menu on, how to open it and how it differs from `columnMenu`.
3. A table of the five default commands and an example that moves, removes and adds commands.
4. A live preview with a small grid of US cities.
5. A link to the example in `examples/grid/issues`.

## Action plan

1. I used Claude to assess the issue and draft a claim comment, which I posted.
2. I forked and cloned the repository in Ubuntu on Windows (WSL2) and created a branch.
3. I installed and built the project and ran the link check to record a starting point.
4. I installed Google Chrome inside Ubuntu and ran the header menu end-to-end test, which passed 7 of 7.
5. I started the local site and had Claude click through the example grid in my browser to confirm how the menu behaves.
6. I added the section in three pieces from Claude's drafts, which were based on the source code and the project's guide-writing rules, and I edited the wording.
7. I previewed the guide locally and tested the live preview by hand and with Claude's help.
8. I ran the link check, a whitespace check and the end-to-end test again, and checked the browser console for errors.
9. I compared the command names, weights and parameters in my section with the source code.
10. I pressed the context-menu key myself and found that the browser's own menu also opened.
11. I committed and pushed the change, then added a second commit for a formatting fix and a missing option that the issue asked for.
12. I opened the pull request with a description Claude drafted and I adjusted, including the keyboard problem and the AI disclosure.

## Skills applied

- Claude: I used Claude to assess the issue, draft the claim comment, the section and the pull request description, read the source code and test in my browser. I ran the terminal commands, edited the text, tested by hand, posted the comment and opened the pull request.
- GitHub: I worked from a fork and a branch, followed the project's commit message style, pushed two commits and opened the pull request with test evidence and an AI disclosure.
- Linux/Ubuntu: I set up the project in WSL2 Ubuntu, installed Google Chrome there and ran the project's commands from the terminal.
- Doc-as-Code: I wrote the section in Markdown in the project's repository, added a runnable code preview, previewed it on a local site and ran the link check.
- Testing: I ran the end-to-end test before and after my change, checked the live preview and browser console, and tested the keyboard shortcuts on a real keyboard.

## Result

- **Pull request:** [#23701](https://github.com/neomjs/neo/pull/23701) (merged)
- **Live page:** [Grids guide: Header Command Menu](https://github.com/neomjs/neo/blob/dev/learn/guides/datahandling/Grids.md#header-command-menu)

## Challenges

- The end-to-end test needed Google Chrome inside Ubuntu, so I had to install it there before I could record a starting point.
- The grid has two similarly named settings, `columnMenu` and `headerMenu`, and the section had to make clear what each one does and how they work together.
- Pressing the context-menu key on Windows opened both the grid's menu and Chrome's own menu, while `Shift+F10` opened only the grid's menu. The automated test passed despite this. I reported it in the pull request and kept my change to documentation only.

## Lessons learned

- If my documentation says a key works, I need to press that key myself. A passing automated test did not reveal the second menu.
- When a project's tests run in a browser, I need to check where that browser must be installed. On my setup, it had to be inside Ubuntu.
- I should compare the finished text with every request in the issue. A late check showed that one option, using a custom menu class, was missing.