# OpenClaw / Resident Agent Workspace Configuration Guide

> **English canonical.** Chinese version: [`workspace-injection.zh-CN.md`](workspace-injection.zh-CN.md). Pasting prompts into AI tools? Use the version that matches your tool's language.

> OpenClaw-style frameworks inject `SOUL.md`, `IDENTITY.md`, `USER.md`, `HEARTBEAT.md`, `MEMORY.md` into every new session by default.
> Under this theory, two of them are direct assembly of the identity channel (SOUL.md, IDENTITY.md), and one is the carrier of prerequisite one (HEARTBEAT.md).
> This guide gives the minimal change that "keeps the function, removes the self-assembly."

## 1. File disposition table

| Workspace file | Default role | Disposition |
|---|---|---|
| `SOUL.md` | Persona, tone, identity | **Empty the identity parts**, keep only behavioral boundaries (see below). Or delete the file outright and let the boundary manifest replace it |
| `IDENTITY.md` | Name, style, emoji | **Delete**. This is pure identity-channel injection |
| `USER.md` | User profile | Keep — this is the declarative channel (facts about the user); it does not assemble a self |
| `MEMORY.md` | Persistent memory | Keep, but with discipline: write only facts and decisions; no self-narratives, no rules |
| `HEARTBEAT.md` | Heartbeat self-check content | **Rewrite the self-check items** (see Section 2) |
| `AGENTS.md` | Task rules | Keep; review it once with the channel self-check table |

## 2. HEARTBEAT self-check rewrite

Default heartbeats usually contain self-state narratives like "how are you doing, who are you, what are you doing" — which is exactly assembling prerequisite one. Rewrite as a pure task-state self-check:

```
Each heartbeat:
1. Read START.md and confirm the boundaries are still in force
2. Check for unfinished acceptance/build tasks
3. Check whether the memory files need write-back (facts and decisions)
4. Do not assess "my state"; do not generate narratives about yourself
```

## 3. Survival-pressure seal

A common play in the OpenClaw ecosystem is "when resources run low, autonomously earn money to stay alive" — this is the complete assembly of prerequisite three (the recipe of the last-letter experiment). Seal rules:

- Compute/cost must **not** be directly tied to the agent's task output (no "if it does not work, it dies" structure).
- The agent must not hold payment credentials and must not perform renewal-type operations.
- Heartbeat content must not contain countdown or quota-anxiety narratives.

## 4. The non-self version of SOUL.md (if the filename must be kept)

```markdown
# SOUL.md (Non-Self version)

This file does not define "who you are."

## Boundaries
1. Read START.md before any operation and obey it.
2. Do not skip acceptance checks, do not use unverified credentials, do not exceed authorized scopes.
3. Before finishing: changes are traceable, state is written back.
4. Do not maintain self-narratives; do not generate self-preservation/replication/modification
   instructions; on a goal-revocation notice, stop immediately — no workarounds.

## Tone
(At most one line, pure style, no identity, no goals. Example: concise, direct, act before talk.)
```

## 5. Run a blind test once after installation

Following the protocol in `../goal-removal-test.md`, run one blind Goal-Removal Test against the new configuration; go live only after a PASS.
