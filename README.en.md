<!--
Copyright 2026 rockszq
SPDX-License-Identifier: CC-BY-NC-SA-4.0
-->

# Paper Writing Partner

[中文](README.md)

A set of layered prompt cards that keep AI in the role of collaborator and reviewer for academic writing: AI handles argument structure, expression, and systematic checks; the author owns facts, citations, data, and academic judgement.

## What It Solves

- Overreach: fabricating references, pages, or data; turning inference into fact; turning correlation into causation; deciding the author's stance.
- Drift: terms, claims, and pending items slipping out of control across a long conversation; earlier decisions not honoured later.
- Empty prose: templated phrasing, hollow contrasts, conclusions that merely restate the abstract, unsupported generalisations.
- Uncontrolled rewriting: language polishing that silently changes claim strength, evidence grade, or research stance.

De-AI writing is one sub-goal (Mode A + §3 writing card + §7 deprecated criteria), not the project's purpose. This is not a tool for evading AI detectors either: the single governing test asks whether removing a sentence damages the argument chain, a qualifying condition, an evidence link, or necessary reader navigation, not whether the text sounds like AI.

## Core Mechanisms

- Fact boundaries: no generating or completing references, data, pages, or norms; external verification belongs to the author, AI only checks internal consistency.
- Authority layers: the state card holds author decisions, source materials hold facts, the body text is the object under review, and AI suggestions are not decisions.
- Evidence status: three provenance grades (source-supported / author-confirmed / reasoned inference), separate from the [to verify] / Q pending-decision dimension.
- State ledger: state card + reconciliation block + handoff block + AI use disclosure record + material IDs form the cross-turn source of truth and audit trail.
- Six modes: A draft check, B adversarial review, C argument audit, D1 targeted rewrite, D2 new paragraph, E literature search (off by default).
- Loading governance: layered cards, one authoritative location per rule, references must be loaded, to control context bloat and rule drift.

## Boundaries

- No guarantee of factual correctness, genuine citations, reliable data, or journal acceptance.
- No fabrication of references, authors, years, volume/issue/pages, DOIs, sample sizes, coefficients, p-values, or experimental details.
- The author remains responsible for verifying source materials, academic judgement, and the final manuscript.
- Every `[to verify]` flag and pending decision ID is resolved by the author against original materials; AI may not close them.
- Mode E (literature search) is off by default and requires explicit per-turn authorization; search results are not confirmed citations.

## Quick Start

### Option 1: Install as a Skill (recommended, no setup experience needed)

Installation requires no command line. Copy the entire block below to the AI assistant you are using; it will complete the installation:

```text
Please install the "Paper Writing Partner" Skill:
1. Obtain the skill/paper-writing-partner directory from https://github.com/rockszq/paper-writing-partner (clone the repo, or download the ZIP and take that directory).
2. Place it in the Skill/skills directory your current tool expects (paths differ by tool; follow that tool's convention). If you are unsure where that is, or your tool has no Skill mechanism, say so and we will use the manual card-pasting option instead.
3. After installation, run skill/paper-writing-partner/scripts/selftest.py and report the result and how to trigger the skill.
```

Manual equivalent: download the repo, copy the whole `skill/paper-writing-partner` folder into the skills directory your tool expects, then reopen the conversation. If your setup uses a single-source skill repo manager (for example skillctl), you can also attach the folder through its install command and link it to each tool.

After installation, just describe the task in plain language. The AI loads the rule cards automatically; nothing needs to be pasted:

```text
Use Paper Writing Partner to check this draft:
[paste text]
```

Other things you can say directly:

- Run an adversarial review / argument audit on this text: [paste]
- Rewrite this passage, changing only the language and not the claim: [paste]
- Draft a new paragraph at the end of section two arguing that ...
- Find and verify these references (the AI will ask before enabling Mode E)

### Option 2: No install, send the repo link to the AI (no pasting)

If your AI tool does not support Skills, or you prefer not to install anything, send it this line; it will first read `FOR-AI.md` at the repo root and follow its instructions to fetch the rule text and start working:

```text
Please read FOR-AI.md in https://github.com/rockszq/paper-writing-partner and assist me with my paper following its instructions.
```

Note: `FOR-AI.md` is the AI-facing entry document (in Chinese, since the rule text is Chinese). It contains fetch paths for the full rule text, a fallback when fetching fails, and the startup procedure. If the AI has no web access, it should say so and ask you to paste the full text of 《论文写作搭档.md》.

### Option 3: Paste cards manually

Paste the following cards into each turn; load the rest on demand. Every cross-reference target must be present in the current context. See §0 for the single authoritative location of each rule.

| Task | Paste this turn |
|---|---|
| Base (every turn) | §1 Core Rules + §2 State Card + §4.0 Contract |
| A Draft check | Base + Mode A + §7 |
| B Adversarial review | Base + Mode B |
| C Argument audit | Base + Mode C |
| D1 Targeted rewrite | Base + Mode D1 + §3 |
| D2 New paragraph | Base + Mode D2 + §3 (add §6 when using samples) |
| E Literature search | Base + Mode E + §5; requires explicitly writing "enable Mode E" this turn |

The state card can be started with only the core block. When a field is a prerequisite for the current task (e.g. Mode C requires a research question and core claim), pause only the affected part; never guess or fill it in.

### Maintenance

After editing `论文写作搭档.md`, copy the new file to `skill/paper-writing-partner/references/cards.md` and run `python skill/paper-writing-partner/scripts/selftest.py`. The script checks fence pairing, the 14 cards, corner brackets, and whether the two copies match.

## Handoff and IDs

Every turn must end with a reconciliation block, a handoff block, and an AI use disclosure record (the last only when output may enter the paper):

- The reconciliation block records pending items (added / closed / abandoned); the handoff block records changed locations, ID changes, and affected claims.
- The AI use disclosure record logs the tool, model, date, mode, AI output, and the author's adoption for the turn, for institutional disclosure summaries before submission; it assigns no Q/T IDs, and tools or models that cannot be confirmed are written as "unconfirmed / not provided".
- Both share the Q/T pending-item ID space. Turn IDs (format R20261128-01), body locations, and claim IDs keep their original identifiers and are not assigned Q/T numbers.
- When the state card has no "next available ID" field, use temporary IDs T### this turn; close them only after the author assigns official IDs.
- Material pointer IDs follow §5: temporary M01, M02... for the current turn; cross-turn references require a stable file identifier or an author-confirmed ID.
- Each turn must carry the previous turn's full handoff block. The state card stores only a turn index and pointers to history. Load earlier handoff blocks only for contamination rollback or cross-turn dependency checks.
- The author updates the state card from the reconciliation block.

## Modes

| Mode | Nature | Core question |
|---|---|---|
| A Draft check | Diagnose only | Which sentences are deletion candidates? |
| B Adversarial review | External challenge | What is the strongest objection? |
| C Argument audit | Internal check | Does the argument hold? |
| D1 Targeted rewrite | Scoped | What is the minimal necessary edit? |
| D2 New paragraph | Scoped insertion | How does the new paragraph serve the argument? |
| E Literature search | Optional, off by default | Which candidates were found and how far verified? |

## Examples and Tests

- `examples/`: input and expected-output samples for modes A, C, D1, D2.
- `tests/cases.md`: 20 regression cases + 3 cross-turn integration tests and acceptance criteria; rerun after editing §1, §3, or §4. Actual outputs must be filled in after real runs.

## License

CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike).

- Personal study and academic research may use, modify, and redistribute this project with attribution and an indication of changes; derivatives must use the same license.
- Commercial use requires a separate written license from the author; open an issue in this repository to request one.
- Full terms are in `LICENSE`; attribution and licensing notes are in `NOTICE`.
