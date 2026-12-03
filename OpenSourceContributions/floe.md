# [Floe](https://github.com/jannskiee/floe)

I added a section to Floe's relay docs that lists the addresses and ports a firewall has to allow for its secure file transfers. I checked each address, port and claim against the code and cited the source of each in the pull request.

## The issue

**Issue:** [Docs: say which addresses and ports a firewall has to allow for floe.one](https://github.com/jannskiee/floe/issues/793)

- Floe is an open-source tool for sending files securely between two devices, as a web app, a command-line tool and a desktop app.
- The docs said that strict firewalls can block a direct connection, but no page listed the addresses and ports a network has to allow.
- The maintainer wrote the new section and asked for it to be added to the relay page, linked from the troubleshooting page, and registered in the project's claim map.
- The maintainer also asked me to check every address, port and claim against the code, and to say in the pull request where each one came from.

## The audience

People whose transfers never start on a work or school network, and the network administrators.

## Deliverable

1. A new section, "What a firewall has to allow", at the end of `docs/how-it-works/relay-connection.mdx`: a four-row table of addresses and ports, and three short paragraphs. The keyword "ports" added to the front matter of the same page.
3. A sentence at the end of the "The transfer never starts" entry in `docs/troubleshooting.mdx`, linking to the new section.
4. An entry in `.claude/skills/docs-verify/references/claim-map.md` that points the project's connection topic at the new section.
5. A table in the pull request description that shows where each address, port and claim comes from.

## Action plan

1. I read the issue and the project's contribution guide, and noted what the maintainer wanted.
2. I claimed the issue and waited until I was assigned to it. 
3. I forked the repository, cloned it and created a branch.
4. I ran the project's docs check to get a clean starting point: no hard failures and four existing notes.
5. I traced each address, port and claim in the maintainer's draft to the code or docs that support it, and wrote down the file and line for each.
6. I added the new section, the troubleshooting sentence and the claim map entry, and ran the docs check after each edit.
7. I searched for dashes the project does not allow, ran the project's other checks and previewed both pages on my computer.
8. I committed the change, pushed it and opened the pull request with the source table and a test plan.



## Skills applied

- GitHub: Forking, cloning, creating a branch, committing, and submitting a pull request.
- Claude: I used Claude to explain the code, suggest commands, and draft the pull request description. I made the edits, ran every check, filled in the source table and submitted the pull request myself.
- Testing: I used the project's automatic docs checks to test my own change before anyone reviewed it.
- Git: I noticed my own mistake by comparing the change I expected with the change Git reported.

## Result

- **Pull request:** [#798](https://github.com/jannskiee/floe/pull/798) (merged)
- **Live page:** [Relay fallback when a direct connection is impossible](https://www.floe.one/docs/how-it-works/relay-connection#what-a-firewall-has-to-allow)

## Challenges

- The relay addresses are not written anywhere in Floe's code. The server asks Cloudflare for a list and keeps three of its eight entries, so I proved the ports from the code that picks them and its tests, not from a single line.
- Two claims had no code behind them: that the plain `floe.one` address serves the web app, and that direct connections use ports chosen for each transfer. I left both as the maintainer wrote them and said so in the pull request.
- My first paste of the troubleshooting sentence joined onto an existing line, and a second attempt left a stray space. Git showed one line removed where I expected none, which is how I found both.

## Lessons learned

- I write down the change I expect before I check it. Comparing the two caught every mistake in this contribution.
- When a maintainer supplies the wording, the real work is checking it, and a table of sources makes the review quick.
- A new docs page only stays correct if something points to it, which is why the claim map entry mattered.