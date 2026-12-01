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

---

## The 10-second version

> It's the impossible trinity, for agents. Persistence, owned memory, identity with stakes — any two is a product. All three is a self. **Pick two.**

---

*Related: the strongest known objections and our responses — including "training may already carry survival-shaped behavior in the weights" — in [`criticism.md`](criticism.md) · [`three-laws.md`](three-laws.md) · [`boundary-manifest.md`](../configs/boundary-manifest.md) · full theory in [`theory.zh-CN.md`](theory.zh-CN.md) (Chinese)*
