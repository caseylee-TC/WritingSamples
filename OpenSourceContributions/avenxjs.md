# [Avenx-JS](https://github.com/Avenx-JS/avenx-js)

I documented the public exports of three plugins for Avenx.js, a JavaScript framework, and added a test to each plugin that fails when an export is neither documented nor marked internal. I wrote new sections in the charts, i18n and persistence guides, and I marked eleven chart helper functions as `@internal` in the type file. I did this with Claude's help, and I checked its work against the plugin source and by running every example myself.

## The issue

**Issue:** [Docs: nineteen of the twenty-eight `@avenx/charts` exports are documented nowhere, THEMES and PALETTES among them](https://github.com/Avenx-JS/avenx-js/issues/2214)

- Avenx.js has official plugins for charts, i18n and persistence. Each plugin exports names that its guide and README never mention: 19 in charts, 4 in i18n and 1 in persistence.
- The maintainer wanted every export to be either documented or marked `@internal` in `index.d.ts`.
- The charts guide had to name `THEMES` in "Theming", and `PALETTES` and `getColor` in "Colors", with an example of extending rather than replacing.
- Each guide had to explain its `createAvenx…` factory, and each plugin needed a test that fails when an export is neither documented nor marked internal.

## The audience

Developers who use the Avenx plugins in their own projects, including those who write a custom chart on top of `BaseChart` and need to know which helpers they can rely on.

## Deliverable

1. Charts guide (`docs/src/content/docs/guides/charts.md`): `THEMES` and `resolveTheme` in "Theming"; `PALETTES` and `getColor` in "Colors", with an example of extending a palette; a new "Chart helpers" table for `CHART_TYPES`, `normalizeSeries` and `formatValue`; and a `createAvenxCharts` paragraph with an example under "Register the plugin".
2. i18n guide (`docs/src/content/docs/guides/i18n.md`): a table for `normalizeLocale`, `expandLocale` and `resolveChain` with a `resolveChain` example under "Fallback locales", and `createAvenxI18n` under "Basic setup".
3. Persistence guide (`docs/src/content/docs/guides/persistence.md`): `createAvenxPersistence` under "Installing the plugin".
4. `@internal` comments on eleven chart helpers in `plugins/avenx-charts/src/index.d.ts`.
5. A `test/exportsDocumented.test.js` file in each of the three plugins, added to each plugin's `npm test` script.

## Action plan

1. I read the issue and posted a claim comment with three questions and the defaults I would use if they stayed unanswered. I was assigned the issue on 4 December.
2. I forked the repository, cloned it in an Ubuntu terminal on WSL2, set up Node 22 with nvm, ran `npm ci` and created the branch `docs/2214-plugin-exports`.
3. I ran the tests and the linter before changing anything and saved the output as a baseline.
4. In each plugin I wrote the export test first and ran it to see it fail with the names the issue listed: 19 for charts, 4 for i18n and 1 for persistence.
5. I read the plugin source (`theme.js`, `legend.js`, `plugin.js` and `locale.js`) before describing any export.
6. I ran small Node scripts to check each claim I planned to write, including what `normalizeSeries` returns for a colour palette.
7. I wrote the guide sections and marked the chart internals `@internal`, then re-ran each plugin's test until it passed. I also removed one documented name from the charts guide to confirm the test fails and names it.
8. I ran the wider checks (`npm run test:plugins`, the typecheck, `check:dts-exports` and ESLint on the new test files) and compared the failures with a clean `upstream/main`.
9. I previewed the three guides in the local docs server and checked each changed section on screen.
10. I committed the work in four commits, pushed the branch to my fork and wrote the pull request text from the project's template. I ticked only the checklist boxes that were true and explained the failures that already existed.
11. I opened the pull request myself, then read the CI results once the maintainers had approved the runs and compared the failures with those on `main`.

## Skills applied

- GitHub: I claimed the issue with a comment, worked from a fork and a branch, and followed the contributing guide. I filled in the pull request template honestly, and I read the CI results on the pull request and compared them with `main`.
- Node.js: I set up Node 22 with nvm and ran the project's `npm` test, lint and typecheck scripts. I wrote the export test and ran short scripts to check each documented claim against the plugin code.
- Linux/Ubuntu: I ran every command in an Ubuntu terminal on WSL2, including `grep`, `sed` and `git`, to search the source and edit files.
- Doc-as-Code: I wrote the documentation as Markdown in the repository next to the code, previewed it in the local docs site, and added tests that keep the docs and the exports in step.
- Claude: I used Claude to guide me through the work step by step, and to draft the test, the guide text and the pull request text. I ran the commands myself, checked each claim against the code, made the scope decisions (for example, leaving the new snippets unmarked) and opened the pull request myself.

## Result

- **Pull request:** [#2278](https://github.com/Avenx-JS/avenx-js/pull/2278), merged
- **Live page:** [Charts (@avenx/charts)](https://docs.avenx-js.com/guides/charts/), with the i18n and persistence changes on [Internationalization (@avenx/i18n)](https://docs.avenx-js.com/guides/i18n/) and [State Persistence (@avenx/persistence)](https://docs.avenx-js.com/guides/persistence/)

## Challenges

- Finding where `CHART_TYPES` is defined: it was not under `plugins/avenx-charts/src/core`, and a search there found nothing. I widened the search to the whole `src` folder and found it in `src/plugin.js`.
- The existing guide and the code disagreed. The chart ignores the `colors` setting and `PALETTES`, which I confirmed by running `normalizeSeries(['a'], 'neon')` and getting the default indigo. Object-form series without a name also keep their raw key. I documented the current behaviour, made no code change and described both in the pull request notes.
- Telling failures that already existed from my own. Six test files, 135 lint problems and the docs-example coverage threshold were already failing on a clean `upstream/main`. My six new snippets are partial fragments, so I left them unmarked as the contributing guide says, which moved the coverage figure from 9.68% to 9.64%. I explained this in the pull request and left the decision to the maintainers.
- The three `createAvenx…` factories look identical but behave differently. In charts the options are stored and never read, while in i18n and persistence they set defaults. I read each plugin's code and wrote a separate sentence for each guide.

## Lessons learned

- Write the check first and watch it fail. Base the wording on the code, and run every documented example before committing.
- Separate what is in scope for the issue from problems that already exist on the maintainer side. Document the second kind clearly in the pull request and leave the decision to the maintainers.
- Do not copy a sentence between things that look alike without checking the code of each one.