<!-- GitHub profile README for @dbsectrainer -->

# Donnivis Baker

Cloud security, federal compliance automation, and AI governance — with the evidence that it works.

[LinkedIn](https://www.linkedin.com/in/donnivis-baker-cissp-pmp/) · [npm](https://www.npmjs.com/~dbsectrainer) · [MCP Registry](https://registry.modelcontextprotocol.io)

<picture>
  <source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="/assets/banner-mobile-dark.svg">
  <source media="(max-width: 700px) and (prefers-color-scheme: light)" srcset="/assets/banner-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="/assets/banner-light.svg">
  <img alt="Focus areas: compliance automation, AI governance, and agent tooling" src="/assets/banner-light.svg" width="100%">
</picture>

## Now shipping

Latest public releases and repository updates across the projects below.

<!-- NOW:START -->

- **2026-11-16** — [**nist_800_53_scanner**](https://github.com/dbsectrainer/nist_800_53_scanner) · repository update
- **2026-11-09** — [**enterprise-grade-checklists**](https://github.com/dbsectrainer/enterprise-grade-checklists) · repository update
- **2026-11-04** — [**mcp-server-health-monitor** 1.0.1](https://www.npmjs.com/package/mcp-server-health-monitor) · npm release
- **2026-11-04** — [**mcp-legal-doc-analyzer** 1.0.1](https://www.npmjs.com/package/mcp-legal-doc-analyzer) · npm release
- **2026-11-04** — [**mcp-eval-runner** 1.0.1](https://www.npmjs.com/package/mcp-eval-runner) · npm release

_Latest: 2026-11-16._
<!-- NOW:END -->

## Flagship work

**[AEGIS](https://github.com/dbsectrainer/AEGIS)** — Multi-cloud federal security framework aligned to FedRAMP High, NIST 800-53 Rev. 5, DoD Cloud SRG, and NIST 800-207, with Terraform modules and authorization artifacts.
`Terraform · AWS · Azure · GCP · LocalStack`

**[AI Safety & Governance](https://github.com/dbsectrainer/ai-safety-governance)** — Full-stack model governance with JWT/RBAC, a model registry, host monitoring, GDPR/HIPAA/CCPA checks, an audit trail, and Docker deployment.
`Python · FastAPI · React · TypeScript · SQLite/PostgreSQL`

**[NIST 800-53 Scanner](https://github.com/dbsectrainer/nist_800_53_scanner)** — Evidence-driven Rev. 5 assessment with read-only collectors, versioned policy-as-code rules, OSCAL output, and Prometheus/Grafana monitoring.
`Python · Flask · OSCAL · Docker`

<details>
<summary><strong>More projects</strong></summary>

- **[Secure GenAI on AWS](https://github.com/dbsectrainer/Secure-Generative-AI-Platform-on-AWS)** — Bedrock + RAG reference platform with Guardrails, PII redaction, WAF/GuardDuty, and SAM-local end-to-end tests. `Python · AWS SAM · Terraform · Bedrock`
- **[ICRAF](https://github.com/dbsectrainer/integrated-cyber-risk-compliance)** — Browser-only CMMC 2.0 / NIST 800-171 dashboard: 110-practice tracker, risk register, and IaC/CI control verifier. `React 19 · TypeScript · Vite`
- **[Federal Document Triage](https://github.com/dbsectrainer/federal-doc-triage-agent)** — LangGraph workflow for document intake, classification, routing, and approval, with optional Bedrock/Comprehend/Textract integrations. `Python · LangGraph · AWS`
- **[Enterprise Checklist Dashboard](https://github.com/dbsectrainer/enterprise-grade-checklists)** ([live](https://dbsectrainer.github.io/enterprise-grade-checklists/)) — Eight-domain progress tracker.
- **[Cloud Security Best Practices](https://github.com/dbsectrainer/cloud-security-best-practices)** ([live](https://dbsectrainer.github.io/cloud-security-best-practices/)) — FedRAMP/NIST documentation hub.
- **[Mandarin Pathways](https://github.com/dbsectrainer/Mandarin-Pathways)** ([live](https://dbsectrainer.github.io/Mandarin-Pathways/)) — Mandarin learning PWA and Flutter app.

Each repository states what is verified and what is not; see `docs/evidence/verification-report.md` where present.

</details>

## MCP servers

Six local-first servers, published on npm and listed in the [official MCP registry](https://registry.modelcontextprotocol.io). Verified on Node.js 26 LTS; minimum is 20.19+ (trace-inspector 22.13+, eval-runner 22.5+). Run any package with `npx -y <package>@latest`.

- **[mcp-agent-trace-inspector](https://github.com/dbsectrainer/mcp-agent-trace-inspector)** · [npm](https://www.npmjs.com/package/mcp-agent-trace-inspector) — Local-first tracing, cost estimates, diffs, and audit logs for MCP agent workflows.
- **[mcp-cost-tracker-router](https://github.com/dbsectrainer/mcp-cost-tracker-router)** · [npm](https://www.npmjs.com/package/mcp-cost-tracker-router) — Offline token/cost tracking, budget alerts, and model-routing suggestions.
- **[mcp-data-pipeline-connector](https://github.com/dbsectrainer/mcp-data-pipeline-connector)** · [npm](https://www.npmjs.com/package/mcp-data-pipeline-connector) — Cross-source SQL over CSV/JSON, PostgreSQL, and REST via embedded DuckDB.
- **[mcp-eval-runner](https://github.com/dbsectrainer/mcp-eval-runner)** · [npm](https://www.npmjs.com/package/mcp-eval-runner) — YAML-driven regression tests for MCP servers and agent workflows.
- **[mcp-legal-doc-analyzer](https://github.com/dbsectrainer/mcp-legal-doc-analyzer)** · [npm](https://www.npmjs.com/package/mcp-legal-doc-analyzer) — Local clause extraction, risk flagging, compliance checks, and version diffs.
- **[mcp-server-health-monitor](https://github.com/dbsectrainer/mcp-server-health-monitor)** · [npm](https://www.npmjs.com/package/mcp-server-health-monitor) — MCP-native health checks, schema-drift detection, and local history.

## Open source

- **Merged:** [microsoft/generative-ai-for-beginners #698](https://github.com/microsoft/generative-ai-for-beginners/pull/698) — grammar and function-calling documentation fixes.

## Stack

- **Languages:** Python · TypeScript · JavaScript · SQL · HCL · Bash
- **Cloud & platforms:** AWS · Azure · GCP · Docker · Kubernetes · Terraform · GitHub Actions
- **Security & compliance:** NIST 800-53 · FedRAMP · CMMC 2.0 · NIST 800-171 · Zero Trust · OSCAL · OPA · SBOM
- **AI/ML:** PyTorch · TensorFlow · scikit-learn · LangGraph · Amazon Bedrock · RAG

## Contact

[GitHub](https://github.com/dbsectrainer) · [LinkedIn](https://www.linkedin.com/in/donnivis-baker-cissp-pmp/) · [npm](https://www.npmjs.com/~dbsectrainer) · [MCP Registry](https://registry.modelcontextprotocol.io)

The best way to reach me is through GitHub or LinkedIn.

---

**Secure by design. Verified by evidence.**

[Verification report](https://github.com/dbsectrainer/dbsectrainer/blob/main/docs/evidence/verification-report.md) · [Maintaining this profile](https://github.com/dbsectrainer/dbsectrainer/blob/main/MAINTAINING.md)
