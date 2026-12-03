# [prod-forge/terraform](https://github.com/prod-forge/terraform)

I corrected an RDS connections alarm in this AWS Terraform setup whose text said "about 80%" for both environments, which is only right for dev. I fixed the wording across the alarm, variables and comments, and regenerated the module READMEs with terraform-docs.

## The issue

**Issue:** [Fix the RDS connections alarm wording: 80% is only right for dev](https://github.com/prod-forge/terraform/issues/1)

- The project is a Terraform setup for running an application on AWS, with separate dev and prod environments and a written guide next to the code.
- One alarm warns when the database has too many connections. Its text said "about 80% of max_connections" everywhere. That is true for dev (90 of about 112) but not for prod (320 of about 450, about 71%).
- The wrong sentence appeared in the alarm's own description, in variable descriptions across several files, in a comment in the prod settings file, and in a generated README.
- The maintainer asked for a range ("about 70-80% of max_connections, depending on the instance class") instead of a single number, a corrected prod comment, and a README regenerated with terraform-docs instead of edited by hand.

## The audience

Engineers who run or tune this infrastructure and read the alarm text and variable descriptions to decide what threshold to set.

## Deliverable

1. The corrected `alarm_description` in `infrastructure/modules/alarms/main.tf`.
2. Corrected descriptions for the `rds_max_connections_alarm` variable in `infrastructure/modules/alarms/variables.tf`, `infrastructure/modules/stack/variables.tf`, `infrastructure/environments/dev/variables.tf` and `infrastructure/environments/prod/variables.tf`.
3. A corrected comment in `infrastructure/environments/prod/terraform.tfvars` (about 70%, about 450 connections). The dev comment stayed as it was, because 80% is right there.
4. The module READMEs `infrastructure/modules/alarms/README.md` and `infrastructure/modules/stack/README.md`, regenerated with terraform-docs.
5. The finished item removed from the list in `docs/open-issues/README.md`.

## Action plan

1. I read the issue and the project's contributing rules.
2. I commented on the issue to claim it. I said I am a technical writer new to Terraform, described my plan, and asked four questions with a default answer for each.
3. I waited for the maintainer's reply and assignment before starting.
4. I forked the repository and set up a Linux environment on Windows (WSL2) with Terraform and terraform-docs.
5. I ran the project's checks before changing anything, so I had a baseline.
6. I searched the repository for the wrong wording and found a file the issue had not listed (the stack module).
7. I edited the files in the order the plan set out.
8. I read my own diff and fixed a missing closing quote before running the checks.
9. I ran `terraform fmt`, `terraform validate` for bootstrap, dev and prod, and `terraform test`.
10. I regenerated the two READMEs with terraform-docs and confirmed that only those two files changed.
11. I made one commit with a Conventional Commits message, rebased on the latest main and pushed.
12. I opened a pull request that followed the project's template and showed the one live change as a text diff.

## Skills applied

- GitHub: I followed a project's rules for commits, hooks, checks and pull request templates. 
- Claude: I used Claude to read an unfamiliar Terraform codebase and traced one setting through its modules, variables and environment files. I made the edits, ran the checks and wrote the pull request myself.
- Doc-as-Code: I used a docs generator (terraform-docs) and kept generated files in sync with the code. I told apart a text-only change from one that would rebuild a live resource, and I left the alarm's name untouched.


## Result

- **Pull request:** [#6](https://github.com/prod-forge/terraform/pull/6)
- **Live page:** [Alarms module README](https://github.com/prod-forge/terraform/blob/main/infrastructure/modules/alarms/README.md)

## Challenges

- I am a technical writer, and I had not used Terraform before. I had to learn how variables, modules and environment files fit together before I could tell which files carried the wrong sentence.
- The issue listed some files, but the same wording was also in the stack module. I found it by searching, and I asked the maintainer about it in my claim comment.
- I could not run `terraform plan`, because it needs AWS credentials. I agreed with the maintainer beforehand that I would show a text diff and that he would check the plan.
- A missing closing quote in one variable description would have broken the code. I saw it when I read my diff.

## Lessons learned

- A fact repeated in many files needs one search of the whole repository, not a check of the files the issue lists.
- Generated documentation should be regenerated from the code, never edited by hand.
