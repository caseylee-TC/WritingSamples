# [Kamra PMS](https://github.com/Kamra-PMS/kamra-pms)

I wrote a step-by-step tutorial for Kamra PMS, an open-source hotel management system, that shows Python developers how to build, register and test a country pack, the module that sets each country's tax and invoice rules.

## The issue

**Issue:** [Docs: tutorial, write your first country pack](https://github.com/Kamra-PMS/kamra-pms/issues/258)

- Kamra PMS is an open-source hotel management system. It decides tax, invoice labels, ID documents and payment methods through a "country pack", a small Python module for each country.
- The maintainers wanted more country packs, and asked for a step-by-step tutorial to get them.
- The only guidance was a short section in `CONTRIBUTING.md` that listed the required functions. It did not show a contributor how to build, register and check a pack.
- The issue listed six topics the tutorial had to cover: what a country pack is, copying the Thailand pack, writing the room and food-and-drink tax logic, registering the pack, testing it, and adding an eval check before opening a pull request.

## The audience

A contributing developer who knows Python but has never opened Kamra.

## Deliverable

1. A new tutorial, `docs-site/write-a-country-pack.md`, that covers all six topics from the issue.
2. A sidebar entry for the tutorial in `docs-site/.vitepress/config.mts`, under Connect, after "Country setup & e-invoicing".
3. A link to the tutorial in the "Country packs" section of `CONTRIBUTING.md`.

## Action plan

1. I read the contribution guide and the documentation style guide.
2. I forked and cloned the repository and created a branch from `develop`.
3. I studied the repository with AI assistance to plan how to build the deliverables.
4. I installed a test environment so I could see the screens where a country pack appears and run the testing workflow the tutorial describes.
5. I drafted the tutorial with AI assistance, then cleaned up and rewrote the draft myself.
6. I tested the steps of the tutorial in the test environment.
7. I added links to the tutorial in the docs sidebar and in `CONTRIBUTING.md`.
8. I built and ran a preview of the docs site to check the tutorial and that its links work.
9. I committed, pushed and opened a pull request, following the contribution guide. The commit message credits Claude as co-author.

## Skills applied

- GitHub: Fork, clone, branch, commit and pull request.
- Tech writing for a developer audience. I also found and followed a style guide.
- Claude: I set up Claude to check claims, run tests and troubleshoot technical problems. I searched an unfamiliar codebase to find the files that mattered.

## Result

- **Initial pull request:** [#362](https://github.com/Kamra-PMS/kamra-pms/pull/362).
- **Final merge:** [#363](https://github.com/Kamra-PMS/kamra-pms/pull/363).
- **Live page:** [Write a country pack](https://kamrapms.com/docs/write-a-country-pack)

## Challenges

- I had to work out how to set up AI assistance to work with the repository, and when to use it and when not to.
- I had to install and run a test environment.
- I had to rewrite and restructure the tutorial the AI drafted, so it fit the style guide and the reader.
- My first pull request conflicted with a sidebar change that landed on `develop` while I was working.

## Lessons learned

- My first pull request (#362) conflicted with a change to the docs sidebar made while I was working, and the maintainer rebased it for me. Next time I will sync with the upstream `develop` branch right before opening the pull request, so the conflict is mine to fix.