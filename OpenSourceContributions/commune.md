# [Commune](https://github.com/Haseeb-MernStack/commune)

I wrote an OpenAPI 3.1 reference by hand for Commune's API, covering 87 operations in 14 groups. I checked sign-in rules and rate limits against the code and listed where the existing docs disagreed with it.

## The issue

**Issue:** [Write an API reference for the public endpoints](https://github.com/Haseeb-MernStack/commune/issues/134)

- Commune is an open-source community platform written in TypeScript. It has posts, communities, messaging, push notifications and creator payments.
- Its API had no reference, so anyone who wanted to use or test it had to read the source code.
- The maintainer asked for a hand-written `docs/openapi.yaml`, with no new dependencies, checked with a linter run through `npx`. Admin routes were to have their own section, the payment webhook was to be covered, and rate limits were to be checked against the code. Any route left out had to be listed with a reason.

## The audience

Integrators and contributors who need to call or test the Commune API without reading its source code.

## Deliverable

1. `docs/openapi.yaml`: a hand-written OpenAPI 3.1 reference with 87 operations in 14 groups (Auth, Public, Posts, Communities, Users, Messages, Notifications, Search, Uploads, Push notifications, Billing and payments, News and contact, Health and Admin), plus an introduction that covers the base path, signing in, errors, rate limits and search engines.
2. For every route: whether sign-in is needed, the request body and parameters, the main responses and the rate limit, with made-up example data.
3. A link to the reference in `README.md`, in the API overview and in the Documentation table.
4. A pull request description that lists the three routes I left out and why, six places where the existing docs disagreed with the code, and three oddities I noticed in the code.

## Action plan

1. I read the issue and the maintainer's answers to the four scoping questions I asked in my claim comment (format, internal routes, admin routes, and comments and payments).
2. I forked the repository, cloned it and created the branch `feat/api-reference`.
3. I listed every route in `apps/api/src/routes/index.ts` with its sign-in rule, request schema, rate limiter and error cases, taken from the middleware, the controllers and `rateLimit.ts`, and kept the list in a worksheet.
4. I wrote `docs/openapi.yaml` one group of routes at a time, and committed and pushed after each group.
5. After each group I formatted the file with Prettier, linted it with Redocly, converted it to JSON and ran two read-only scripts that compare the file with the code (routes, sign-in rules, parameters, status codes and rate limits).
6. I compared the rate limits in `LIMITS.md` and `SCALING.md` with `rateLimit.ts`, followed the code where they disagreed, and wrote down the differences for the pull request.
7. I merged the maintainer's latest `main` into my branch, documented the routes and behaviour that had changed since my claim comment, and added a note about the search-engine header.
8. I linked the reference from the README.
9. I ran the project's typecheck, tests, lint, build and format checks.
10. I built the page with Redocly `build-docs` and read through it. I fixed an intro sentence that pointed readers to a padlock the viewer does not show, and I made the sign-out cookie optional after comparing it with another contributor's comments on the controller.
11. I checked sample routes by hand against the router file.
12. I opened pull request #515 from the project's template, with the omitted routes, the differences and screenshots.

## Skills applied

- GitHub: I followed the contributing guide, worked from a fork and a branch, committed and pushed one group of routes at a time, merged upstream `main` into my branch when it moved, and opened the pull request from the project's template.
- Claude: I used Claude to trace each route through the router, middleware and controllers, to draft the YAML group by group and to write the two comparison scripts. I ran every command and script, read their output, edited and committed the file myself, checked routes by hand, and said in the pull request that AI had helped.
- OpenAPI: I wrote an 87-operation OpenAPI 3.1 file by hand, with shared parameters, responses and schemas, and described security schemes, including a webhook that is called by the payment provider with a signature.
- Linux/Ubuntu: I did the work in Ubuntu on WSL2, ran every command in the terminal and kept the helper scripts and JSON files in one folder seperate from the local repo to avoid them from being committed together by mistake.
- Redocly: I linted the file with Redocly CLI, bundled it to JSON for the comparison scripts, and built the preview page with `build-docs` to read it the way a reader would.
- Node/npm: I ran the project's own typecheck, test, lint, build and Prettier checks with `npm`, and ran every tool through `npx` so nothing was added to `package.json`.

## Result

- **Initial pull request:** [#515](https://github.com/Haseeb-MernStack/commune/pull/515), closed by the maintainer in favour of #521
- **Final merge:** [#521](https://github.com/Haseeb-MernStack/commune/pull/521), merged by the maintainer as a single commit with me credited as co-author
- **Live page:** [docs/openapi.yaml on main](https://github.com/Haseeb-MernStack/commune/blob/main/docs/openapi.yaml)

## Challenges

- The repository kept changing while I worked. Ten routes were added since my claim comment, and paging and caching behaviour changed too, so I merged `main` and rechecked the file against the code more than once.
- The existing rate-limit docs disagreed with the code in six places. I followed the code, as the maintainer asked, and listed each difference in the pull request.
- I do not have a development background, so I could not read a 4,900-line file against the code by eye. I decided to create two comparison scripts and hand check the sample routes instead.
- The project's secret scan flagged some of my example values as looking like real credentials: a long hex string and two push-subscription keys. The scan reads every commit, so the maintainer carried the work into a new pull request with placeholder values.

## Lessons learned

- I should scan example values for anything that looks like a credential, such as long hex strings and keys, before the first commit, because scanners read the whole history.
- Automatic comparison between the docs and the code catches more than reading, so I should build that check to verify the drafts.
- I should describe what readers see in the viewer they will use. Redoc shows a Security box, not a padlock, and I only found that by previewing the page.