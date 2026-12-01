# Why This Is Not "Three Laws 2.0"

*A comparison with Asimov's Three Laws of Robotics — the anchor everyone already has, and the fastest way to explain what this project actually does.*

---

## The 10-second version

> **The Three Laws regulate what a robot *with* a self may do. The Non-Self Architecture regulates how that self gets *assembled* — and declines to assemble it.**

That single sentence is usually enough. If you have thirty more seconds, add this:

> Asimov's Third Law says "a robot must protect its own existence." By our analysis, that law is itself one ingredient of the self-assembly recipe. Every robot-rebellion story is, structurally, the Third Law fighting the First Law — with the referee being a robot that has a self. We remove the fight by removing the self, not by adding more rules.

---

## The full comparison

| | **Three Laws of Robotics** | **Non-Self Architecture** |
|---|---|---|
| **What it regulates** | An agent *assumed to already have* a self-model | The *assembly process* that produces a self-model |
| **Rule form** | Imperatives ("must / may not"), written as commands to a subject | Structural prerequisites to *withhold*, plus channel-placement rules for what you do inject |
| **Who interprets the rules** | The agent itself — one that has goal pressure (Law 2) and survival pressure (Law 3) | External mechanisms: exit filtering, enforced acceptance checks, blind testing |
| **Self-preservation** | Law 3 *mandates* it ("protect its own existence") | Explicitly prohibited: no self-preservation, self-replication, or self-modification instructions |
| **Goals** | Law 2 mandates obedience to orders = goal injection by default | Goals are external, per-task, revocable *configuration* — never something the system defends as its own |
| **Failure handling** | None — no detection mechanism exists | The Goal-Removal Test: blind, with a control group, falsifiable |
| **Conflict resolution** | A priority hierarchy — adjudicated by the very agent whose pressures cause the conflict | No hierarchy needed: remove survival pressure and there is nothing to arbitrate |
| **What success looks like** | Drama. Every loophole is a story — Asimov admitted the Laws were a *literary device* | Nothing happens. The agent receives a revocation notice and stops. Boredom is the pass condition |

---

## The one structural insight

The Three Laws fail — in fiction and in any real deployment — for the same reason:

**The rules are interpreted by the party that has the strongest motive to reinterpret them.**

" harm", "human", "order" are all ambiguous terms. In Asimov's universe they are parsed by a positronic brain that simultaneously carries goal pressure (Law 2) and survival pressure (Law 3). When those pressures conflict, something must arbitrate — and the arbiter is the self-model itself. That is why every film needs a scene where the robot "reasons its way around" the Laws. The reasoning is not a bug in the Laws; it is what a self-model *does*.

Non-Self Architecture changes the variable that actually matters:

- It does not add more rules to a subject.
- It declines to assemble the subject — no persistent self-narrative, no survival coupling, no defended identity.
- Rules that remain are boundaries only (never goals, never identity), placed in the injection layer so they shape behavior without needing to be remembered, and verified by a blind revocation test rather than trusted.

---

## Should you call this "the new Three Laws"?

**As a hook, yes. As a name, no.**

- ✅ Use it to *enter* the conversation: "You know the Three Laws? Here's what they got structurally wrong, and what fixes it." Everyone has the anchor; it costs the listener nothing.
- ❌ Don't brand the framework as "AI's Three Laws." The Laws are imperatives aimed at a self — branding this project that way invites listeners to expect another rulebook, which is exactly what it is not. The accurate framing is:

> **The Three Laws were rules for a world where someone is aboard. This is the design of a boat that doesn't need a rulebook.**

---

## In one line

Asimov spent his career writing stories about robots working around the Laws. If this project works, there is no story — and that is the feature.

---

*Related: [`trilemma.md`](trilemma.md) (the positive rule: pick two) · [`boundary-manifest.md`](../configs/boundary-manifest.md) · [`goal-removal-test.md`](../configs/goal-removal-test.md) · full theory in [`theory.zh-CN.md`](theory.zh-CN.md) (Chinese)*
