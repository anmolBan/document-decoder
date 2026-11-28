# Contributing to Document Decoder

Thank you for helping more people understand the documents that run their lives!

## The most useful contributions

1. **Local knowledge.** Your state's electricity tariff quirks, rent registration and stamp-duty rules, a regional helpline, or rules from another country. Add them to the matching file in `skills/document-decoder/references/`.
2. **New document types.** A school fee receipt, a property tax bill, a vehicle RC, a gig-work contract. Add a section to an existing reference, or a new `references/<topic>.md` and a row in the table in `SKILL.md`.
3. **New test cases.** A fictional document plus a realistic question and checks, in `skills/document-decoder/evals/<case-name>/`. Copy an existing case's layout.
4. **Corrections.** Rules change. If something is outdated, open an issue or a PR with a link to the official source.
5. **Languages.** Try the skill in Tamil, Bengali, Marathi, Telugu or any other language and report what could be better.

## Rules

- **Never commit real personal documents** or real names, numbers or addresses. Use fictional data and mark files `SAMPLE DOCUMENT - FICTIONAL DATA FOR TESTING`.
- **Cite official sources** (regulator, government or company websites) for any rule, limit or deadline you add.
- **Explain, don't advise.** The skill helps people understand documents; for medical, legal and investment decisions it points to professionals.
- Keep `SKILL.md` short. Put detail in `references/`.

## Before opening a PR

```bash
python tools/validate.py
```

CI runs the same check. If you have Claude Code, you can also run the test cases:

```bash
cd skills/document-decoder
claude plugin eval . --scaffold
```

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/), e.g. `feat(rental): add Karnataka registration rules`, `fix(medical): correct sodium critical range`.
