# Project writing convention

When writing or revising scientific prose, avoid possessive attribution of
ideas, theories, models and calculations to individual people. Prefer neutral
wording such as "the theory", "the model", "the calculation in [reference]",
or "the construction of A and B". Collective first person is welcome:
"we find", "we see", "our model", "our calculation".

Keep proper citations and established names such as "Yang-Mills theory" and
"Gross-Neveu model". This is a prose convention, not a request to remove credit,
rename technical terms, or alter verbatim titles and quotations. Use neutral
constructions for other conceptual possessives when they read naturally.
Apply the rule to new and revised text; do not rewrite archived papers or the
second-line package solely for style.

This project-wide note records the user instruction of 13 November 2026.

# Planning a paper

Before choosing the scope of a new paper, read `LONG_MARCH.md`,
`RESEARCH_PLAN.md`, `OUTPUTS_PLAN.md` and `TIMELINE.md`. Consult `THESIS.md`,
`PREDICTIONS.md`, the latest paper and its response, and the relevant idea
files and second-line research plan to recover the scientific context.

Starting with the 1990 paper, each completed manuscript must meet the
15,000-token minimum defined in `OUTPUTS_PLAN.md`.

Reading the plans is required; following their proposed research agenda is
not. Their topics, priorities, sequencing and interpretations are revisable
guidance, not binding commitments or established scientific results. Choose
the next question from the current evidence, unresolved mechanisms and the
discoveries available at the paper's historical date. Explain a material
change of direction briefly and update the active plan when useful. Current
user instructions take precedence.

In particular, consider how a proposed effective-string calculation advances
the broader connection to superstrings, gauge dynamics and confinement
discussed in `LONG_MARCH.md`. A focused effective-theory paper can be justified;
the broader construction should remain visible when choosing successive
papers. This reminder does not prescribe the subject of the next paper.

Recorded at the user's request on 17 November 2026.

# What counts as progress

`PREDICTIONS.md` is the measure. A paper or a calculation advances the
programme in one of three ways: a registered prediction is reproduced or
refuted inside the programme; a new prediction with its derivation is
registered before its test; or an input that an earlier paper took by hand
is derived. Everything else is support, and the text says that the programme
stands where it was: checks, restatements, results in a simplified model,
eliminated candidates and routes that do not work. When a ticket closes,
classify the exit as reached, narrowed (a candidate eliminated, the next one
named; the programme stands where it was) or blocked (the decisive
computation remains and is stated as the next target), and state what
research stays open.

Recorded at the user's request on 26 November 2026.

# Files and closed routes

1. One statement in one place. Before opening a file, look for the one that
   owns the result. If the new text replaces a statement, edit the old one in
   the same commit. If it only uses it, link it and do not repeat the proof.
   A paper of the series may recapitulate the earlier ones; notes, ideas and
   covers link.
2. A file in `ideas/` needs open work of its own. When a paper carries an idea
   out, its row in "Ideas without a file" keeps the state, the open tests and
   what would refute it, and the file is removed.
3. A closed route takes one line where it was tried: the route, the
   calculation that closes it with its scope, its escapes, and the commit and
   lines of the calculation. It gets no file, section or table of its own. A
   bound or no-go that a surviving result uses stays with that result, and a
   registered prediction that fails stays in `PREDICTIONS.md` with its number.
4. A closed route needs a calculation. "Not found" and "not derived" are not
   closed routes. Delete the line when its hypothesis fails.
5. Do not open a ticket or a calculation whose goal is to rule something out,
   unless the user asks for that test or it is a registered prediction.
6. Referee reports, responses, author checks and work plans are removed once
   the paper has absorbed them. The folder README keeps the "Review history".
   `SOURCES.md` stays: it says what was actually read.
7. The PDF is built from the Markdown (`outputs/build_article.py`). Do not
   commit the intermediate `.tex`.
8. If a deleted file holds one line worth keeping, save it in an issue and
   cite the issue in the commit message; if the line is dropped, quote it
   there. When in doubt, keep the file.

# Integration without pull requests

Integrate finished work directly on the repository's default branch as
set on GitHub (usually `main` or `master`; check with
`gh repo view --json defaultBranchRef`). Fast-forward when the history allows it, otherwise merge
locally, then push the default branch. Do not open pull requests. A side
branch is for work in progress only; merge it back as soon as the work
is complete and delete it afterwards. User instruction of 20 November 2026.
