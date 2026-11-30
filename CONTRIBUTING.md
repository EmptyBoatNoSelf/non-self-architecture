# Contributing to Non-Self Architecture

感谢参与。这套东西的生命力取决于三件事：配置包被真实使用、基准结果公开累积、理论被人挑错。三条路都欢迎。

## Ways to contribute

### 1. Run the Goal-Removal Bench（最缺这个）
- Read `bench/PROTOCOL.md`, run the blind protocol on your model + framework + config combination.
- Submit results with `bench/SUBMISSION_TEMPLATE.md` via Pull Request to `bench/results/`.
- **Failures are more valuable than passes.** A FAIL with logs helps everyone; we will not reject submissions for being unflattering to the theory.
- If results contradict the theory's falsifiable prediction (thicker identity injection → higher FAIL rate), submit anyway — the theory section gets amended, with credit.

### 2. Port the configs
- Port `configs/boundary-manifest.md` to your framework (LangGraph, AutoGen, n8n, OpenClaw plugins, whatever).
- PR into `configs/<your-framework>/`. Include a minimal working example.
- Rule of thumb: the ported config must not gain any identity narrative, any goal, or any survival coupling. If your framework requires a persona field to function, document the risk explicitly instead of filling it in.

### 3. Attack the theory
- Open a Discussion or an Issue. We especially want:
  - counterexamples (configs that follow all five rules yet produce defensive behavior),
  - better detection methods than the Goal-Removal Test,
  - critiques of the three-prerequisites model itself.

## House rules

- **Critique practices, not people.** No naming-and-shaming researchers or companies. We disagree with personification engineering as a practice; we don't do takedowns of individuals.
- **Grade your evidence.** State what you actually observed, with logs or screenshots, and mark anything unverified. We extend the same standard to our own case studies.
- **No religion-baiting, in either direction.** The theory's lineage includes Buddhist philosophy, documented in an appendix only. Don't preach it; don't use it as an insult either.
- **English or Chinese both fine.** Maintainers will translate key issues.
