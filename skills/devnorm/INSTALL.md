# Install DevNorm 4.0.0

This package provides the `devnorm` workflow skill and independently invocable helpers with the development standard, task-specific methods, runtime resources, and licenses. Ordinary method reading needs the agent's existing tools, not the source repository's Bun build environment.

## Verify the package

Candidate `9a5b266519d514db757989576744d88058af3f43b07e83a263041b7c08be280e`. For a complete distribution or delivery checkout, check the root `artifact.json` and `SHA256SUMS` against the trusted release, including listed files, contents and executable modes.

With only an installed skill, check its source, version and scope in the installation manager. Use a trusted copy of the same release or a trusted manager manifest covering the entire skill to check the installed file list, hashes and executable modes. Otherwise record file integrity as unverified. Use `provenance.json` and `THIRD_PARTY_NOTICES.md` for origin and licenses. Invoke the skill in a fresh session and check its loaded path and version in the host record. If only a path is available, compare its files with the trusted release manifest. If only the skill name is visible, record discovery and leave the loaded version unverified.

| Location | Generated release | Delivery repository |
| --- | --- | --- |
| Native plugin root | `plugin/` | Repository root |
| Standalone skill | `agent-skills/devnorm/` | `skills/devnorm/` |
| Claude marketplace | Root `.claude-plugin/marketplace.json` points to `./plugin` | Root marketplace points to `./` |

Keep one effective installation per skill in each host. The two exported skill trees are identical in content and modes.

## Unified local installation with mo

On the maintainer's managed Mac, use the registered DevNorm source through `mo skills upgrade devnorm`, then `mo skills check devnorm` and `mo skills ls devnorm --details`. The source registration must identify the accepted release and content hash. A missing registration is a setup condition, not permission to update unrelated sources.

mo owns local installation, scope, backups, and checks. Source generation remains DevNorm's responsibility. Installation does not publish this repository or make every target project adopt the standard. Existing project rules remain authoritative.

## Install the skill with npx

From the target project, use the local delivery checkout as the source. For a private preview use its extracted `agent-skills/` directory in place of `/path/to/devnorm-kit`:

```sh
npx --yes skills@1.8.1 add /path/to/devnorm-kit --skill devnorm --agent codex --agent cursor --copy
```

Use `--agent claude-code` for the standalone Claude skill alternative. Choose either this alternative or the native Claude plugin for that host. `--copy` produces independent complete copies. Without `-g`, installation is project-scoped. Select global scope explicitly when intended.

Use `samuelj1519/devnorm-kit@<release-tag-or-full-commit>` only after verifying the exact public tag or commit at the release destination. Use the local source for a private preview.

Use the same pinned CLI's `list`, `check`, and `update` commands for published Git versions. Reinstall a local source to refresh it. To remove this one skill from every project-level consumer and its shared canonical directory, run `npx --yes skills@1.8.1 remove devnorm --yes`. Per-agent removal may retain shared content used by other compatible agents. An installer success does not prove model behavior. Verify the entry and method resources in a fresh client session. Reference: [skills CLI 1.8.1](https://github.com/vercel-labs/skills/blob/v1.8.1/docs/commands.md).

## Cursor

pstack's official Cursor entry is `/add-plugin pstack` because it is listed in Cursor's marketplace. DevNorm is not listed there. Use the verified standard-skill installation above or mo's configured Cursor consumer for local delivery. Do not assume `/add-plugin devnorm` works before listing or marketplace registration.

For an isolated native plugin session, run:

```sh
cursor-agent --workspace /isolated/project --plugin-dir /path/to/plugin-root
```

Use the generated `plugin/` directory or the delivery repository root. In a new session, select `/devnorm` from the supported skill UI before the task when available. Confirm the loaded entry and packaged method. CLI and IDE acceptance are separate. Native marketplace registration in the CLI uses `cursor-agent plugin marketplace add <git-url>` and requires a published accessible Git source. It is separate from plugin selection/activation.

Keep the full skill directory for Cursor copies. Its local and Cloud Agents discovery behavior must be verified separately; a plugin cache alone does not prove either is loaded. Reference: [Cursor plugins](https://cursor.com/docs/plugins), [pstack installation](https://github.com/cursor/plugins/tree/main/pstack#install).

## Claude Code

Temporary loading uses `claude --plugin-dir /path/to/plugin-root`. Invoke `/devnorm:devnorm` in a fresh session. Existing compatible wrappers, such as a user-configured `claude-glm`, may pass the same plugin arguments. Record the actual model/provider separately.

For native installation check `claude plugin marketplace add --help` and `claude plugin install --help` on this client. Choose the authorized scope for each operation separately. Stop that operation if this client cannot apply its approved scope. In the target project and Claude configuration, set `devnorm_market_scope` and `devnorm_install_scope` to their approved values (`user`, `project` or `local`), then run:

```sh
claude plugin marketplace add /path/to/release-or-delivery-repository --scope "${devnorm_market_scope:?set the registration scope}"
claude plugin install devnorm@devnorm --scope "${devnorm_install_scope:?set the installation scope}"
claude plugin list --json
```

For a private preview, register the extracted local package root. To register a GitHub source, verify the exact public tag at the release destination first. Set `devnorm_release_tag` to that verified tag, then use `"samuelj1519/devnorm-kit#${devnorm_release_tag:?set the verified public tag}"` with the approved registration scope. Check the ID, version and enablement with `claude plugin list`. A new session must discover `/devnorm:devnorm`. Choose either the native plugin or the standalone `.claude/skills/devnorm/` installation. [Claude plugin installation](https://code.claude.com/docs/en/plugins/install)

To replace `devnorm@devnorm-local`, add the new marketplace and disable the old plugin in its existing scope. Install `devnorm@devnorm` in that scope and verify the new version and skills before uninstalling the old ID with `--keep-data`. Remove the old marketplace after checking that it has no remaining installations. If the new installation fails, check which ID is enabled and restore the old plugin when the new one is inactive.

## Runtime requirements

Ordinary methods read documents. Methods that need tools check actual availability and authorization first. A new model run requires existing Java, a TLC jar, and Node with native TypeScript support or Bun. Set `JAVA` and `TLA2TOOLS` and use the packaged controlled entry; it does not install tools. Python is needed only for selected Chinese-writing helpers. Pele rendering is optional. Keep Mermaid and explicit limitations if unavailable.

## Update or remove

Choose a fixed new version, preserve target-project content, and replace the complete owned installation through its manager. Do not mix files from versions. mo updates accepted DevNorm releases, not unreviewed third-party upstream content.

For npx installation, remove only the selected `devnorm` skill with the pinned CLI. For Claude native installation, use `claude plugin uninstall devnorm@devnorm --scope "${devnorm_install_scope:?set the recorded installation scope}"` in the configuration and project where it was installed. Keep plugin data with `--keep-data` and remove the unused marketplace only from its recorded scope with `claude plugin marketplace remove devnorm --scope "${devnorm_market_scope:?set the recorded registration scope}"`. The temporary plugin directory lasts for the session. Verify removal in a fresh session. Preserve project records, real data, and other skills.

## Acceptance scope

File checks, schemas, tests, models, installation, client discovery, and real model tasks prove different things. Cite the maintainer’s acceptance record for the exact release when that decision is needed. With only a skill copy, report the observed installation, discovery or runtime result and leave missing release evidence unverified. Mark a check `not_run` only when it is known not to have started. No commit, push, public listing, or unrelated installation follows automatically from these instructions.

## Select skills

Read the generated README skill list. Native plugins contain all entries. With skills CLI, choose `--skill devnorm` for the main workflow, `--skill devnorm-review` for one complete helper, or `--skill '*'` for every entry. Each copied skill is self-contained. Do not mix versions. Explicit helper entries carry Claude/Cursor invocation metadata and Codex policy metadata; actual host behavior still needs verification.

The current local mo integration manages the main skill for Codex/Cursor copies. Do not claim helper copies are installed merely because a new bundle was generated; native plugin and skills-CLI selection have separate acceptance.
