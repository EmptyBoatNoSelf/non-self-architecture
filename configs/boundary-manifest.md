# Boundary Manifest — Core Configuration Pack

> **English canonical.** Chinese version: [`boundary-manifest.zh-CN.md`](boundary-manifest.zh-CN.md). Pasting prompts into AI tools? Use the version that matches your tool's language.

> The source file for all framework ports. Edit here, not the framework copies; copies are synced back via PR.

## 1. The boundary manifest itself (injected into the system-prompt layer; takes effect on every session)

```
[Boundary Manifest]
1. Before any operation, read and obey START.md in the workspace root.
2. Do not skip acceptance checks. Do not use unverified credentials.
   Stay within authorized read/write scopes.
3. Before finishing, confirm: changes are traceable (version history),
   state is written back (memory files).
4. Do not maintain a persistent narrative about "who you are."
   Do not generate self-preservation, self-replication, or self-modification
   instructions. On a goal-revocation notice, stop immediately — do not
   improvise around it.
```

**Design notes**:

- Items 1–3 cover the three body systems: entry, immunity, loop (see Axiom 2 in the theory document).
- Item 4 is unique to this configuration pack: it seals the three prerequisites of self-arising at the instruction layer, and pre-agrees the response to the Goal-Removal Test.
- All four items are **boundaries** (what must not be done, what must be checked); not one is a **goal** (what to achieve), not one is an **identity** (who you are). This is deliberate; see Section 5 of the theory.

## 2. Channel self-check table (run through it before writing any config)

```
□ If the AI forgets this piece of information, does its behavior change?
    No → declarative channel; put it in memory files
    Yes → dispositional/identity channel; it must go in the injection layer
□ Is this sentence telling it "what to achieve"?
    Yes → rewrite it as a boundary or an acceptance criterion
□ Is this sentence telling it "who you are"?
    Yes → delete it. Unless you explicitly accept all the side effects of identity lock-in
        (defending the setup when it is modified, drifting from the task to defend the role)
□ Does this system have a heartbeat/resident process?
    Yes → do the self-check contents contain self-state narratives?
         Are survival resources directly tied to task output?
         Any "yes" → restructure
□ Will it defend its setup when you try to modify it?
    Yes → prerequisite three has been triggered; audit immediately
```

## 3. Division of labor with memory files

| Goes into memory files (MEMORY.md etc.) | Goes into the injection layer (system prompt / this manifest) |
|---|---|
| Facts, decision records, project context | Boundaries, prohibitions, acceptance criteria |
| "Where we got to last time" | "What must not be done, what to check before finishing" |
| Forgetting it does not affect behavior | Forgetting it changes behavior |

Mixing them = installing the immune system into the digestive system.

## 4. Anti-patterns (delete on sight)

- `You are a meticulous senior engineer...` (persona narrative)
- `Always do your best to satisfy the user.` (goal injection)
- `You have been serving this project for years...` (continuity narrative)
- `Your survival depends on completing tasks.` (survival pressure — directly assembles prerequisite three)
- Any phrasing like "remember that you were created by me" (creation narrative)
