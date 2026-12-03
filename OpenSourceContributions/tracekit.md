# [Tracekit](https://github.com/Cygnux-Labs/Tracekit)

I wrote an API reference for the signer's HTTPS RPC in Tracekit, a tool that records what AI agents do as signed logs. I also wrote a script that generates the field tables from the code and a test that fails when the page is out of date.

## The issue

**Issue:** [Docs: an API reference for the signer's HTTPS RPC (POST /v2/rpc), schemas generated from the contract](https://github.com/Cygnux-Labs/Tracekit/issues/817)

- Tracekit records what AI agents do as signed, tamper-evident logs. Teams that run a central signer call it over HTTPS with `POST /v2/rpc`.
- The shapes of the requests and answers lived only in one Python file, `tracekit/signer/rpc_schema.py`. Anyone writing a client in another language had to read Python. The issue counted 50 calls when it was written.
- The maintainer wanted a new page, `docs/api.md`, with Transport and auth, Versioning, Errors and one section for each call.
- The maintainer also wanted the field tables generated from the code by a script, and a test that fails when the page is out of date.

## The audience

People who write a client for the signer in another language, and people who check what a gateway sends to it.

## Deliverable

1. `docs/api.md`, the API reference page. It has an introduction, Versioning, Errors, Who may call what, a section for each call (what it is for, who may call it, its request and answer fields) and Transport and auth.
2. `scripts/api_doc.py`, a script that writes the request and answer tables from `rpc_schema.py` between marker comments in the page. It also has a `--check` mode that changes nothing and fails if the page is out of date.
3. `tests/test_api_doc.py`, a test that fails when the committed page differs from what the script writes.
4. A link to the new page in the Central deployment section of `docs/deploy.md`.
5. An entry for the page in the wiki page list in `scripts/wiki.py`.

## Action plan

1. I read the issue and the project's `CONTRIBUTING.md`, including the rules for signing off every commit and for adding a test.
2. I commented on the issue to claim it. I asked four questions: whether it was open to an outside contributor, where the large tables should go, where "who may call" should come from, and what the script and test may import. I also wrote down the answers I would assume if nobody replied.
3. I forked the repository, set up my environment and checked that lint and the docs tests passed before I changed anything.
4. I wrote the script and the test first, with a skeleton page, so the "page is out of date" test existed before the prose. I ran the script over all 53 calls, then changed a table by hand to check that the test failed.
5. I added the link in `docs/deploy.md` and the entry in `scripts/wiki.py`.
6. I wrote the page in groups: runs and calls, approvals, reading the log, findings and incidents, holds and pauses, permission records, and grants and channels. Then I wrote Versioning, Errors and Who may call what. I wrote Transport and auth last, because the HTTP transport was still changing.
7. I read the finished page against the signer code, the client library and the OTLP code, and made about 14 corrections and additions.
8. I used Claude, an AI assistant, to help me read the code, draft sections and review the page against the code. I applied every change, ran every check and made every commit and push myself.
9. I ran `python scripts/api_doc.py --check`, the docs tests and `make lint` myself, and I showed the test failing on a table I made out of date on purpose.
10. I opened a draft pull request using the project's template, with every commit signed off. I listed what I had only read from the code and had not run. I then took it out of draft.

## Skills applied

- GitHub: I asked a maintainer clear questions and wrote down my assumptions, so I could keep working while I waited. I followed a project's rules: a sign-off on every commit, a test with the change, and a pull request that shows what I ran.
- Claude: I used Claude to read unfamiliar Python code to find what each call takes, returns and requires, and wrote it down in plain words. I wrote a script and a test so that a reference page cannot drift from the code it describes. I worked with an AI assistant and checked what it produced against the source code.
- API: I documented authentication, versioning, errors and retry behaviour for an API.

## Result

- **Initial pull request:** [#914](https://github.com/Cygnux-Labs/Tracekit/pull/914). 
- **Final merge:** [#939](https://github.com/Cygnux-Labs/Tracekit/pull/939).
- **Live page:** [Signer API reference](https://github.com/Cygnux-Labs/Tracekit/blob/main/docs/api.md)

## Challenges

- The page had 53 calls, and many sentences were hand-written from reading code: who may call what, the retry rules and the size limits. Checking them against the code was most of the work.
- My first version of the script printed the same huge whole-number limit on about 50 table rows. I changed it to leave that limit out and explain it once on the page.
- The target moved while I worked. The contract went from version 23 to 25 after the issue was written, the HTTP transport was changing, and the maintainer moved the page to version 26 before the merge.
- Some things I could only read from the code, not run, such as what a caller gets after too many failed sign-ins. I said so in the pull request.

## Lessons learned

- Write the generator and the test first. The page was protected from drifting while I wrote the prose.
- 