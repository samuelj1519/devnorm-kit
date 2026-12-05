# DevNorm Kit

[![Validate delivery](https://github.com/samuelj1519/devnorm-kit/actions/workflows/validate.yml/badge.svg)](https://github.com/samuelj1519/devnorm-kit/actions/workflows/validate.yml)
[![Tagged release](https://img.shields.io/badge/tagged%20release-v4.0.0-blue)](https://github.com/samuelj1519/devnorm-kit/tree/v4.0.0)
[![MIT license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

DevNorm helps coding agents choose work that improves a real user task. Define critical behavior before implementation, review the exact candidate and verify the outcome at the user’s entry point. Use the main skill to route work and open design, debugging, review or verification guidance as needed.

**Package version in this checkout: `4.0.0`.** Check the installed version and scope in the installation manager. For an installed standalone skill, compare its files and executable modes with the corresponding directory of a trusted release or an authenticated, complete file manifest. Verify discovery and loading separately in a fresh session.

## Install

In your project, use the Skills CLI for Cursor, Codex, or another supported client.

```sh
npx skills add samuelj1519/devnorm-kit@v4.0.0
```

Choose your client, skills, and installation scope when prompted. For Claude Code, check supported scopes in the marketplace and plugin command help. Set `devnorm_market_scope` and `devnorm_install_scope` to the authorized registration and installation scopes respectively (`project`, `local` or `user`).

```sh
claude plugin marketplace add "samuelj1519/devnorm-kit#v4.0.0" --scope "${devnorm_market_scope:?set the registration scope}"
claude plugin install devnorm@devnorm --scope "${devnorm_install_scope:?set the installation scope}"
```

See the installation guide for [Cursor](INSTALL.md#cursor), [Codex and other Agent Skills clients](INSTALL.md#codex-and-other-agent-skills-clients), or [Claude Code](INSTALL.md#claude-code).

## Use

Start a new session in your project and ask the agent to use a skill.

```text
Use devnorm to implement this change and verify the result.
```

Use `devnorm` to choose the workflow for the change. Select a helper when you want to work on one part of a task. Each helper includes its own reference files.

| Skill | Use it to |
| --- | --- |
| [devnorm](skills/devnorm/SKILL.md) | Choose the workflow and checks for a change |
| [devnorm-design](skills/devnorm-design/SKILL.md) | Design interfaces, domain concepts, and shared state |
| [devnorm-debug](skills/devnorm-debug/SKILL.md) | Reproduce a defect and verify the repair |
| [devnorm-review](skills/devnorm-review/SKILL.md) | Independently review a fixed candidate against its requirements |
| [devnorm-verify](skills/devnorm-verify/SKILL.md) | Verify actual behavior in a CLI, service, browser, or native app |
| [devnorm-tdd](skills/devnorm-tdd/SKILL.md) | Develop suitable logic and defect fixes test-first |
| [devnorm-interview](skills/devnorm-interview/SKILL.md) | Clarify requirements through an explicitly requested interview |
| [devnorm-recall](skills/devnorm-recall/SKILL.md) | Recover project history when requested |
| [devnorm-sources](skills/devnorm-sources/SKILL.md) | Inspect upstream sources and capabilities when requested |

Your project rules govern which actions the agent can take and how the project adopts a DevNorm version.

## Verify and contribute

Use the [artifact manifest](artifact.json) to identify this checkout. See the [delivery record](docs/DELIVERY.md) for the checks run on the published version and the [installation guide](INSTALL.md#verify-installation) to confirm that a client loads the skill.

This repository distributes DevNorm. Work on the standard and skill content in the [source repository](https://github.com/samuelj1519/devnorm). For changes to this distribution, read [Contributing](CONTRIBUTING.md).

DevNorm content uses the [MIT license](LICENSE). Bundled materials retain their [licenses and notices](skills/devnorm/THIRD_PARTY_NOTICES.md). The [provenance record](skills/devnorm/provenance.json) identifies their sources and adaptations.
