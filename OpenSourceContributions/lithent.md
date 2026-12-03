# [Lithent](https://github.com/superlucky84/lithent)

I added a Server Rendering guide page to the documentation site of Lithent, a lightweight virtual DOM library. It has server and client examples and an API table, and is registered under English and Korean routes.

## The issue

**Issue:** [docs(site): add an SSR guide page](https://github.com/superlucky84/lithent/issues/125)

- Lithent is a lightweight virtual DOM library with its own documentation site.
- The docs site had no page for `lithent/ssr`. The only reference was the `ssr/README.md` file in the repository, so the site's guide skipped server rendering.
- The maintainer wanted a new English page and a Korean route, registered in the site's routes and sidebar, that follow the existing `Element` page.
- The page had to explain what server rendering with hydration gives you, show the server and client example from the README, cover the API, and point to the `createLithent/express` template.

## The audience

Developers who use Lithent and want to render their pages on the server, then make them interactive in the browser.

## Deliverable

1. `lithentDocs/src/pages/Ssr.tsx`: the English guide page, with an introduction, the server and client code samples, a note on mismatched markup, an API table, a note on escaping, and a pointer to the `createLithent/express` template.
2. `lithentDocs/src/pages/Ssr_ko.tsx`: the Korean route page. It shows English text for now, as the maintainer agreed, and he is translating it in a follow-up pull request.
3. Two new routes in `lithentDocs/src/components/Layout.tsx`: `/guide/ssr` and `/ko/guide/ssr`.
4. A new "Server Rendering" section in `lithentDocs/src/components/Sidebar.tsx`, right after "Web Components", with the Korean labels the maintainer gave me.

## Action plan

1. I read the issue and commented to claim it. I asked where the page should go in the sidebar and whether a docs page needs a changelog entry.
2. I followed the maintainer's answers: a new "Server Rendering" section after "Web Components", no changelog entry, no version change, work from the current `ssr/README.md`, and do not document the `run` export.
3. I used Claude, an AI assistant, to help me read the sources, draft the text and plan each step. I ran every command myself, reviewed the draft before it went into the page, and checked the result.
4. I forked the repository, cloned it, and created the branch `docs/ssr-guide` from the maintainer's `main`.
5. I installed the project and ran the builds once on the clean code, so I knew which warnings were normal.
6. I read `ssr/README.md`, checked it against the exports in `ssr/src/index.ts`, and studied the `Element` page to learn its pattern.
7. I drafted the English text in plain language and reviewed it before building the page.
8. I wrote `Ssr.tsx` and `Ssr_ko.tsx`, registered the two routes, and added the sidebar section.
9. I ran the docs site locally and checked both routes, the sidebar and the code samples. I also clicked through other guide pages to make sure nothing had moved.
10. I ran the docs build, the main build, the test suite and the size check.
11. I made two commits, checked that `main` had not moved, pushed the branch to my fork, and opened the pull request using the project's template, with screenshots and notes.
12. I checked the live page after the merge, deleted my branch, and wrote this case study.

## Skills applied

- GitHub: I used a fork, a branch, two commits and a pull request from the terminal. I found my way around an unfamiliar codebase by following an existing page as my pattern.
- Claude: I used Claude to check the documentation against the source code before writing, so the page matches what the library really exports. Drafted documententation explaining server rendering and hydration in plain words for readers who are not experts.
- Vite: I added a page to a docs site built with Vite, following an existing page as the pattern. I wired up the page, its route and its sidebar entry, and I previewed and built the site locally.

## Result

- **Pull request:** [#127](https://github.com/superlucky84/lithent/pull/127), merged. The maintainer reviewed it against the current README and requested no changes. He then opened [#128](https://github.com/superlucky84/lithent/pull/128) to translate the Korean text.
- **Live page:** [Server Rendering (lithent/ssr)](https://superlucky84.github.io/lithent/#/guide/ssr)

## Challenges

- My two new files failed the project's lint check with 158 errors. I had created them on the Windows side, so each line ended with a Windows line ending the project does not allow. I fixed both files with one command and the errors went away.
- One code sample contains backticks and `${...}`. Inside the page's template string these had to be escaped, or the page would break or show the wrong text.
- Three tests timed out on my first full test run. They passed when I ran that file on its own, and a full re-run passed. I did not change any test settings. I wrote this in the pull request so the maintainer could see it.
- The Korean text had to be English for now. I set `copy.ko` to a copy of the English text and explained in the pull request how it behaves and how to detach it when translation starts.

## Lessons learned

- When I work across Windows and Linux tools, I check line endings before I commit.
- Asking the maintainer a few small questions first meant the pull request matched what he wanted.
- When a check fails, I find out whether my change caused it, and I say plainly what I found.