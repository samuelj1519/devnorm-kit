---
name: devnorm-verify
description: "Verify actual CLI, service, browser, and native behavior."
---

# devnorm-verify

Reuse existing controls for normal acceptance. Create or maintain verification tooling only when explicitly requested; missing tools are not a pass. For manual activation or automatic deployment affecting production, follow [release verification and recovery](references/standard/3-workflow/3.7-verification-and-acceptance.md#verification-and-recovery-after-production-deployment). If the result is unknown, pause expansion and query the original operation.

Read the target project's current rules and exact task inputs. Preserve its scope, existing authorization, cumulative budget, and required verification. Use [the method](references/methods/actual-verification/METHOD.md) for this capability. Read related resources only when needed.

For authorized Git work, check the [staged files](references/standard/6-version-control/6.3-staging-and-commits.md) before committing and the [exact combination](references/standard/3-workflow/integration.md) before integrating. Use [evidence retention](references/standard/3-workflow/evidence-retention.md) when handing off or citing verification.

This skill is independently complete. It does not authorize delegation, installation, commits, external writes, or release. Source and license details are in [provenance.json](provenance.json) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
