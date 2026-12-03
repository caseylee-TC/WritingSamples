# [Softagon Relay](https://github.com/SoftagonSistemas/whatsapp-gateway-relay-softagon)

As a native speaker, I reviewed the Malay console text and documentation of Softagon Relay, a WhatsApp gateway, so they read as natural Malaysian Malay rather than Indonesian. I kept technical terms, translation keys and placeholders unchanged.

## The issue

**Issue:** [[ms] Semakan Bahasa Melayu: i18n + docs/ms](https://github.com/SoftagonSistemas/whatsapp-gateway-relay-softagon/issues/11)

- Softagon Relay is an open-source WhatsApp gateway with a web console and official documentation in ten languages.
- The Malay (Bahasa Melayu) text in the console and the documentation read too much like Indonesian.
- The maintainers wanted a native Malay speaker to review the wording so it sounds natural in Malaysian Malay.
- The review had to keep technical terms and security warnings, leave translation keys and placeholders unchanged, and still pass the project's i18n check script.

## The audience

Malay-speaking people in Malaysia who use the Softagon Relay console and read its documentation, and the maintainers who review the translation.

## Deliverable

1. A language review of the console text in `console/src/i18n/ms.json`.
2. A language review of the Malay documentation in `docs/ms/README.md`.
3. A pull request description with two change tables, one per file, listing each changed line, the old term, the new term and the reason.
4. Notes for the maintainers on the choices I kept on purpose and on the `+60` phone examples.

## Action plan

1. I ran a diagnosis of the issue to check that it was still open, unclaimed and worth doing.
2. I wrote a claim comment in Bahasa Melayu that introduced me, set out my planned approach and listed default answers to my questions.
3. I waited for the maintainers to reply and assign the issue to me before I started work.
4. I forked the repository, cloned it, added the original repository as `upstream` and created a branch from `upstream/main`.
5. I installed the console dependencies, ran the i18n check script and ran the build to get a working baseline.
6. I read `ms.json` and the Malay README and listed the words that sounded Indonesian or unnatural.
7. I checked each candidate term in the Dewan Bahasa dan Pustaka (DBP) PRPM dictionary and decided what to change and what to keep.
8. I edited both files and wrote a change table for each file.
9. I reviewed each `git diff` against my tables, then made two commits in Bahasa Melayu, one per file.
10. I ran the check script and the build again, checked that no build files were staged, and confirmed that `upstream` had not changed the Malay files.
11. I pushed my branch to my fork and opened the pull request with both tables and my notes for the maintainers.

## Skills applied

- GitHub: I followed the issue's rules, claimed the issue with a comment and waited for it to be assigned to me. I worked from a fork and a branch, made one commit per file, checked the upstream before I pushed and opened the pull request with the change tables.
- Claude: I used Claude to diagnose the issue, draft the claim comment and the pull request description, and review my diffs against my tables. I made the language decisions, kept *Gerbang* and *Setempat* after my own checks, ran every command myself, and opened the pull request.
- Localization: I reviewed Malay UI text and documentation against the DBP PRPM dictionary. I separated Malaysian from Indonesian usage, kept the terms consistent across both files and recorded a reason for every change.
- Linux/Ubuntu: I worked in WSL2 Ubuntu. I ran the project's i18n check script and the console build from the command line, and I kept generated files out of my commits.

## Result

- **Pull request:** [#13](https://github.com/SoftagonSistemas/whatsapp-gateway-relay-softagon/pull/13)
- **Live page:** [Dokumentasi Rasmi — Softagon Relay (Bahasa Melayu)](https://github.com/SoftagonSistemas/whatsapp-gateway-relay-softagon/blob/main/docs/ms/README.md)

## Challenges

- The project had switched to Bun, so the documented `npm ci` failed. I used `npm install` instead and made sure the generated `package-lock.json` never went into a commit.
- Deciding which words were really Indonesian was harder than I expected. Some of my first guesses turned out to be acceptable Malay once I checked the dictionary, so I changed only what I could support and recorded the reason.
- The phone examples needed care: the console adds the Brazil prefix `55` to some numbers typed without `+`. I kept the `+` in the Malaysian examples and explained why in the pull request.
- A few terms came down to my own judgement, such as *Gerbang* and *Setempat*. I kept them and listed them in the pull request so the maintainers could object.

## Lessons learned

- I check every term in a dictionary before I call it wrong, because a guess about which language a word belongs to can be wrong.
- A table with one reason per change makes a language review easy to check, and it makes me justify every edit.
- I read how the code treats a value before I change an example, as I did with the phone numbers.