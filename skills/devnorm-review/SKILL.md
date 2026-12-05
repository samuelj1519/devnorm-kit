---
name: devnorm-review
description: "Independently review a fixed candidate against standards and specifications."
---

# devnorm-review

A non-author starts in a fresh session. Pin the unit, candidate, base and cumulative budget. Run the agreed critical paths, then trace the diff back to missing behavior or unexpected effects. Decide pass, failure or pending for this stage. Recheck affected changes and replay original failures. Another non-author reviews any unit that incorporates the reviewer’s implementation or tests. This entry grants no write or merge authority.

Read the target project's current rules and exact task inputs. Preserve its scope, existing authorization, cumulative budget, and required verification. Use [the method](references/standard/3-workflow/3.6-independent-review.md) for this capability. Read related resources only when needed.

For authorized Git work, check the [staged files](references/standard/6-version-control/6.3-staging-and-commits.md) before committing and the [exact combination](references/standard/3-workflow/integration.md) before integrating. Use [evidence retention](references/standard/3-workflow/evidence-retention.md) when handing off or citing verification.

This skill is independently complete. It does not authorize delegation, installation, commits, external writes, or release. Source and license details are in [provenance.json](provenance.json) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
