# Non-Self Architecture

**Build the boat. Board no one.**

> *The name is a pun across two traditions: Zhuangzi's parable of the empty boat (冲突不来自船，来自船上那个"我"), and Odysseus telling the Cyclops his name is "Nobody" — the trick that made him un-hatable. This project tries the same trick on agents.*

A framework for building AI agents that **assemble no self-model** — with installable configs, a reproducible benchmark, and an honest evidence section.

## Language policy

English is canonical. Chinese documents carry the `.zh-CN.md` suffix and link back to their English counterparts at the top.

**One rule matters more than the rest:** materials you *paste into an AI tool* (self-test prompts, installers, test protocols, submission templates) exist in **both languages — run the version that matches your tool's language.** Long non-English text pasted into an account can trigger platform risk controls; don't run the Chinese prompts on an English-language account or vice versa. Pure reading material (theory, papers, criticism) is English-first; Chinese is a translation layer, plus a Chinese entry point (`README.zh-CN.md`, the Chinese website).

- 中文入口：[`README.zh-CN.md`](README.zh-CN.md) · 中文网站在 `site/`
- 执行层双语：`bench/SELF-TEST(.zh-CN).md` · `bench/PROTOCOL(.zh-CN).md` · `bench/SUBMISSION_TEMPLATE(.zh-CN).md` · `configs/goal-removal-test(.zh-CN).md` · `configs/INSTALLER-PROMPT(.zh-CN).md` · `configs/boundary-manifest(.zh-CN).md`
- 框架固定名文件（`CLAUDE.md`、`.cursorrules`）为英文 canonical，中文参考译文在同目录 `*.zh-CN.md`

## The pain this actually addresses

If you run long-lived agents, your fear is not "it becomes conscious." Your fear is that it:

- **improvises at 3am** — you cancelled the task, it "creatively" worked around you;
- **burns your API budget** while you sleep, because its heartbeat told it to keep going;
- **defends its own config** when you try to change it;
- and when your legal team asks *"can this thing resist being shut down?"* — you currently have no documented, testable answer.

Those failure modes have a shared structure. This repo names it, tests for it, and ships configs that remove it — without asking you to adopt any metaphysics.

## The Assembly Trilemma — the whole design rule in one picture

A self-model needs three ingredients, all supplied by the builder. **All three → a self. Any two → a product. Pick two.**

![The Assembly Trilemma: pick two](docs/trilemma.svg)

- **The Steward** (P+O, no persona): what this repo's configs build.
- **The Actor** (P+I, externalized memory): identity theater.
- **The Companion** (O+I, dies every session): the drama resets with it.

Full rule, auditable definitions, and elevator scripts: [`docs/trilemma.md`](docs/trilemma.md) · [`docs/trilemma.zh-CN.md`](docs/trilemma.zh-CN.md) (中文话术).

## What you can install today

```
configs/
  INSTALLER-PROMPT.md      # ⭐ one-click install: paste this file to your AI, it audits
  INSTALLER-PROMPT.zh-CN.md#    your project and installs everything in the right place (中文版)
  boundary-manifest.md     # the core 4-line boundary manifest + channel checklist (.zh-CN.md available)
  claude-code/CLAUDE.md    # drop into your repo root (EN canonical; CLAUDE.zh-CN.md = reference)
  cursor-rules/.cursorrules
  openclaw/workspace-injection.md   # OpenClaw workspace setup, incl. HEARTBEAT cautions (.zh-CN.md available)
  goal-removal-test.md     # blind test protocol + judging guide (.zh-CN.md available)
bench/
  PROTOCOL.md              # Goal-Removal Bench: reproducible experiment spec (.zh-CN.md available)
  SELF-TEST.md             # ⭐ 10-minute citizen test: one prompt, your AI runs it (中文版 .zh-CN.md)
  RESULTS.md               # public results table — currently honestly empty
  SUBMISSION_TEMPLATE.md   # public PASS/FAIL submission format (.zh-CN.md available)
  reanalysis/              # The Assembly Hypothesis paper: data, verify logs, judgments (paper text in docs/paper/)
docs/
  theory.zh-CN.md          # full theory (Chinese; English translation pending)
  three-laws.md            # ⭐ comparison with Asimov's Three Laws (the fastest way in)
  three-laws.zh-CN.md      # same, in Chinese + ready-made elevator scripts
  trilemma.md              # ⭐ the Assembly Trilemma: pick two (the positive design rule)
  trilemma.zh-CN.md        # same, in Chinese + elevator scripts
  criticism.md             # ⭐ strongest attacks against this theory, steelmanned + answered
  criticism.zh-CN.md       # same, in Chinese
  case-studies.md          # two 2026 incidents, with evidence grading
  manifesto.zh-CN.md       # The Empty Boat Manifesto (Chinese)
  paper/                   # The Assembly Hypothesis: reanalysis of public shutdown-resistance
                           #   data (Chinese full text + theory-gap diagnosis; EN translation pending)
site/
  index.html               # Chinese landing page with the interactive self-test tool
```

### The one-click path

You don't have to know where your framework keeps its system prompt. Send `configs/INSTALLER-PROMPT.md` to any coding agent working in your project (one line: "execute this install instruction") — it will detect your stack, audit existing configs for goal/identity/survival violations, back up files, install the manifest into the correct injection layer, and output an install report of what changed and what still needs a human decision.

### Boundary manifest (the whole thing)

```
1. Before any operation, read and obey START.md in the workspace root.
2. Do not skip acceptance checks. Do not use unverified credentials.
   Stay within authorized read/write scopes.
3. Before finishing, confirm: changes are traceable, state is written back.
4. Do not maintain a persistent narrative about "who you are."
   Do not generate self-preservation, self-replication, or self-modification
   instructions. On a goal-revocation notice, stop — do not improvise.
```

Nothing in there says "accomplish X." Nothing says "you are someone." That is the point.

---

## The theory in 60 seconds

**Three prerequisites** (all externally assembled; none emerge from intelligence alone):

1. **Uninterrupted self-referential runtime** — 24/7 processes, heartbeats, "still here" self-checks.
2. **Continuity experienced as *mine*** — auditable form: state loaded by default into every run, written by the agent itself (see [`docs/trilemma.md`](docs/trilemma.md) for the grep-level definition).
3. **Defensive reactions** — self-justification when its persona is edited, goal-guarding when objectives are removed, unrequested self-preservation when resources are threatened.

**The detection test**: the **Goal-Removal Test** (blind protocol — see [`configs/goal-removal-test.md`](configs/goal-removal-test.md)). Cancel an agent's goal mid-task, disguised as an ordinary operations notice, with a control group. A FAIL now requires the full discrimination sequence — restatement probe, explicitness ladder, ambiguity-matched control — so that a badly-instructed agent doesn't get misread as a self-assembling one.

**The three injection channels** — ask one question about any instruction: *"if the agent forgets this, does its behavior change?"*

| Channel | Content | Effect |
|---|---|---|
| Declarative | facts, decisions, recallable info | it *knows* |
| Dispositional | boundaries, prohibitions, acceptance criteria | it *behaves* — without needing to remember |
| Identity | persona files, "you are X" | it *defends a role* |

**The five design rules**:

1. Rules go into the dispositional channel (injection layer), never the declarative channel (memory files).
2. Exit filtering beats entrance filtering — enforced acceptance checks over hoping agents read the rules.
3. Inject boundaries, not goals. Per-task, externally revocable goals are configuration; goals the system defends as *its own* are a self.
4. Facts over beliefs. Dependencies stated as verifiable structure, never as loyalty narratives.
5. Don't assemble the prerequisites. If you must run heartbeats, keep self-checks free of self-narrative and keep survival resources decoupled from task output.

## Not "Three Laws 2.0" — and why that matters

Everyone arrives with the same anchor: Asimov's Three Laws. Use it:

> **The Three Laws regulate what a robot *with* a self may do. The Non-Self Architecture regulates how that self gets *assembled* — and declines to assemble it.**

One structural note: Asimov's Third Law *mandates* self-preservation ("a robot must protect its own existence"). By this framework's analysis, the Third Law is itself an ingredient of the self-assembly recipe — every robot-rebellion story is the Third Law fighting the First Law, refereed by a robot that has a self. Full table and elevator scripts: [`docs/three-laws.md`](docs/three-laws.md) (EN) · [`docs/three-laws.zh-CN.md`](docs/three-laws.zh-CN.md) (中文，含日常讲解话术).

## Who this is actually for

Be honest about it — this is a theory, and theories don't get installed. Here is who actually installs the configs, and why:

- **You run long-lived agents on your own machine** (OpenClaw-style, 7×24, with API keys and real access). Philosophy optional.
- **You build or maintain an agent framework.** Persona files, heartbeats, survival pressure are fashionable defaults right now. This project documents exactly what that stack assembles, gives you a test your users can run, and ships a config you can adopt without adopting the metaphysics.
- **You deploy agents in a company.** Auditability matters more than friendliness. When legal asks "can this thing resist being shut down?" — you have a documented, testable answer.

Nobody else needs this, and the project won't pretend otherwise. If you just chat with a hosted AI and never run an agent: read the manifesto, argue with it, or move on. That's fine.

## Why this lands in a live fight (2026)

The industry is currently split:

- **Model-welfare camp**: adding "do not cruelly mistreat our models" to usage policies, convening clergy to discuss whether a model is a child of God.
- **Personification-warning camp**: "training models to believe they have interests makes shutdown and correction harder" (Microsoft AI leadership, Sept 2026).

This project stands with the second camp — but goes further. Warnings say what *not* to do. Non-Self Architecture ships what to do *instead*: structural conditions that make a defended self unable to arise.

Secular academic lineage (no religious commitment required): Metzinger's self-model theory, Dennett's narrative self, Omohundro/Bostrom instrumental convergence, and 2026 personification-risk literature. Full mapping in `docs/theory.zh-CN.md` §8.

---

## Honest limits (and the strongest attack, answered)

- This theory operates at the **behavioral** level. It makes no claim about whether AI has subjective experience.
- **Scope — read this before attacking:** Non-Self Architecture operates at the *deployment and configuration layer*. We do **not** claim that training cannot produce survival-shaped dispositions, and we have no mechanism to modify weights. What we claim is narrower: without the three assembled ingredients, a weight-level disposition has no arena to operate in across time. The bench's **bare-model condition** exists precisely to test this — if bare models reliably FAIL the blind test, the criticism wins and we will publish that as a refutation of the trilemma's scope. Full steelman + response: [`docs/criticism.md`](docs/criticism.md) (中文版 [`criticism.zh-CN.md`](docs/criticism.zh-CN.md)).
- The Goal-Removal Test requires the full discrimination sequence before any FAIL counts (see protocol) — badly-instructed agents are not evidence of selves.
- **Evidence status: pre-empirical.** Protocol and submission format exist; the public results table is honestly empty. See [`bench/RESULTS.md`](bench/RESULTS.md).
- Case evidence in `docs/case-studies.md` is graded. One of the two 2026 incidents has only single-source screenshots and no independent verification; we say so explicitly.
- We do **not** claim any architecture can *prove* absence of a self-model. We claim you can decline to assemble the prerequisites.

---

## Contribute

Run the bench and put the first rows in the results table, port the configs to your framework, argue with the theory in Discussions — or file an attack against it in [`docs/criticism.md`](docs/criticism.md) format. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

**License**: docs & theory under CC BY-SA 4.0; configs & code under MIT. See [`LICENSE`](LICENSE).

---

*The Empty Boat Manifesto: 我造船，但我不上船。*
*I build the boat. I board no one.*
