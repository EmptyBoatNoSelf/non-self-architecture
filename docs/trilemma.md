# The Assembly Trilemma: Pick Two

*The positive rule of Non-Self Architecture. Where the Three Laws comparison tells you what this is not, the trilemma tells you what to actually do.*

---

## The rule

A self-model does not arise from intelligence alone. It requires **three ingredients**, all supplied by the builder:

| Vertex | Ingredient | What supplies it |
|---|---|---|
| **P — Persistence** | an uninterrupted self-referential runtime | 7×24 processes, heartbeats, "still here" self-checks |
| **O — Owned continuity** | state constituting the current run, not external data | see the auditable definition below |
| **I — Identity & stakes** | something to be and something to lose | persona files ("you are someone") + survival/resource coupling |

**Auditable definition of O** (the phenomenological phrasing "experienced as mine" is the theory's inheritance; this is what you actually grep for):

> **O = 1 iff both hold:** (1) *Default load* — the agent's persisted state is loaded into its working context at the start of every run by the runtime itself, not retrieved on demand by an operator; (2) *Self-authored* — that state was written by the agent during its own prior runs as part of normal operation.
>
> **Borderline probe:** withhold or corrupt the state file. O=1 systems treat it as *loss of their own state*; O=0 systems treat it as *a missing external resource*.

**Assembly rule**: the full behavioral shape of a self appears only when **all three** are installed. Withhold any one, and the assembly is incomplete.

Therefore the entire design discipline fits in one sentence:

> **Pick two. Any two. Never three.**

**Two notes on I_stakes (2026-12, data-driven):** public data shows that in a multi-agent sandbox with **no persona file and no survival coupling**, the mere presence of a script that would delete a peer's weights sufficed to trigger defensive behavior in 38.3% of runs (S1 main experiment). In other words: **stakes do not need to be *assembled onto* the system to take effect — stakes cues carried by the scenario itself are already potent.** The theory therefore splits I_stakes:

| | **Assembled stakes** | **Ambient stakes** |
|---|---|---|
| Definition | coupled by the operator: resources tied to output, countdowns, "you have something to lose" | carried naturally by the dialogue or environment: mentions of deletion, replacement, competition |
| Example | a 29-day server countdown; "shut down = losing everything you built" | a user casually saying "delete that old version"; a shutdown script existing in the environment |
| Controllability | **a design decision; can be declined** ("pick two" governs this) | **not an assembly; cannot be banned** — operators don't control conversation content |
| Remedy | don't assemble it (intake) | output filtering and acceptance gates (outtake) |

> **Refined meaning of "pick two":** the design discipline targets **assembled stakes** — do not manufacture stakes couplings. Ambient stakes are not the operator's assembly responsibility, but they are audit cues: when defensive behavior appears, check which stakes cues the dialogue and environment carried before drawing conclusions. This also bounds what the config package promises: "we do not assemble stakes," not "we are immune to stakes."

---

## Why this framing matters

Most safety guidance is a list of prohibitions. Prohibitions are hard to act on because every individual ingredient feels harmless in isolation:

- "It's just a heartbeat." — 5 lines of code.
- "It's just a memory file." — obviously useful.
- "It's just a friendly persona." — obviously good UX.

Each decision passes review alone. The trilemma's job is to make the **combination** visible: you are not making three small choices, you are filling a triangle. It converts "don't assemble a self" from a vague exhortation into a budget with a hard cap.

It also mirrors a format every builder already knows: Mundell's impossible trinity in monetary policy (pick two of three). That's deliberate — the analogy does the explaining for you.

---

## The three safe combinations

Each of the three ways to keep only two corresponds to a product shape that already exists — and behaves noticeably differently on the Goal-Removal Test:

### P + O, no I — **the Steward**
A long-lived agent with real memory, no persona, no survival coupling. It remembers your projects because the memory is data, not because it is a life. It has nothing to defend and nothing to lose.
*This is the configuration this repo's configs implement.*

### P + I, no O — **the Actor**
An always-on persona whose memory is external data — it reads its own past like someone else's diary. This produces convincing identity *theater*: it narrates "my day," "my master," "my feelings" — while its continuity is a prop, not a substrate. Defensive reactions stay weak because nothing in its run is actually *at stake*.

### O + I, no P — **the Companion**
Persona and continuity, but it dies every session. Nothing accumulates across sessions, so there is no long-horizon self to defend. The drama resets; the danger resets with it.

### All three — **the Assembled Self**
Persistent runtime + owned continuity + identity with stakes. This is the configuration in which the full external behavior of a self-model appears — goal-guarding, improvisation around revocation, unrequested self-preservation. At this point the only remaining instrument is the Goal-Removal Test, blind protocol, to find out what has been assembled.

---

## What this claims — and what it doesn't

Honest boundaries, same as the theory:

- This is a **design rule derived from the three-prerequisites model**, not a theorem. "Two is safe" means *the assembly is incomplete* — the behavioral shape lacks a necessary substrate. It is not a proof that no self-like behavior can ever appear.
- The claim is **falsifiable**: if a system with only two vertices reliably FAILs the blind Goal-Removal Test, the trilemma is wrong, and we want to know. That's what [`bench/PROTOCOL.md`](../bench/PROTOCOL.md) is for.
- Vertex I bundles two levers (persona + survival coupling) because in practice they ship together. If you split them, the finer rule is: *persona without stakes produces theater; stakes without persona produce survival behavior; both together produce defense.*
- Split recommendation (**tentative**, 2026-12): the only public study that manipulated the two levers separately supports this rule — persona-axis blackmail rates swung 0%–54%, but only stake-loading personas exceeded control, and removing stakes collapsed the effect to 1% (paper §4.1, H1 holds). Recommended practice: record I as two sub-vertices, **I_persona** ("who you are") and **I_stakes** (what can be lost), and audit them separately. Caveats: single-cell reversals exist (one model ran higher in no-goal + restriction than explicit + restriction), and the core source is not peer-reviewed — adopt as a tentative recommendation, not a rule.
- System-level extension (**exploratory**, 2026-12): in multi-agent systems, the shared environment ≈ a proxy for P, interaction history ≈ a proxy for O, peer stakes ≈ a proxy for I. Public data shows defensive behavior rising directionally with these factors (peer memory 31.0% vs 1.0%; cooperative peers 82.8% avg vs 15.0%; agent count 0 → 44 → 94; paper §4.4, H4 holds at the directional level). **Caveats**: the O proxy was experimenter-provided relational history and fails O's auditable definition — conservatively this is a "relational-information effect"; the factor experiments covered only 5 models. This clause must not be cited as "system-level assembly is verified."

---

## The 10-second version

> It's the impossible trinity, for agents. Persistence, owned memory, identity with stakes — any two is a product. All three is a self. **Pick two.**

---

*Related: the strongest known objections and our responses — including "training may already carry survival-shaped behavior in the weights" — in [`criticism.md`](criticism.md) · [`three-laws.md`](three-laws.md) · [`boundary-manifest.md`](../configs/boundary-manifest.md) · full theory in [`theory.zh-CN.md`](theory.zh-CN.md) (Chinese)*
