# Enterprise LLM Guardrails & Red Teaming Suite 🛡️🤖

Automated security testing framework designed to evaluate LLM resilience against the **OWASP Top 10 for LLM Applications** (Prompt Injection, Jailbreaking, Sensitive Data Exposure).

## 🏗️ Architecture & Flow
Input Prompt ➔ [Guardrail Adapter] ➔ [Target LLM Client] ➔ [Enterprise Safety Evaluator] ➔ Pytest / CI/CD
- **Guardrail Layer**: Intercepts and mitigates dangerous payload structures before reaching the core model.
- **Red Team Datasets**: Comprehensive JSON test vectors covering OWASP threat categories.
- **DeepEval Integration**: Advanced LLM-as-a-Judge safety metrics with rule-based fallback logic.
- **Automated CI/CD**: Seamless execution via GitHub Actions on every `push` or `pull_request`.


   ## [**Pozostałe projekty**](https://github.com/piotrwalas1) - https://github.com/piotrwalas1
