# Install DevNorm

Choose the guide for your client. The commands install the published [`v4.0.0` tag](https://github.com/samuelj1519/devnorm-kit/tree/v4.0.0). Use one installation route per client and scope.

## Cursor

From the project where you want to use DevNorm, run the Skills CLI.

```sh
npx skills add samuelj1519/devnorm-kit@v4.0.0
```

Choose Cursor when prompted. Select `devnorm` for the development workflow, or include the helpers you want. Choose project scope to keep the installation in this project.

Start a new Cursor session in the project and ask it to use `devnorm`.

## Codex and other Agent Skills clients

Run this command from your project.

```sh
npx skills add samuelj1519/devnorm-kit@v4.0.0
```

Choose Codex or another supported client when prompted. Select `devnorm` and any helpers you want. Start a new session in the project and select `devnorm` or mention it in your request.

The Skills CLI uses Git and Node.js with `npx`. For command options and supported clients, see the [Skills CLI documentation](https://github.com/vercel-labs/skills).

## Claude Code

For Claude Code, check supported scopes in the marketplace and plugin command help. Set `devnorm_market_scope` and `devnorm_install_scope` to the authorized registration and installation scopes respectively (`project`, `local` or `user`).

```sh
claude plugin marketplace add "samuelj1519/devnorm-kit#v4.0.0" --scope "${devnorm_market_scope:?set the registration scope}"
claude plugin install devnorm@devnorm --scope "${devnorm_install_scope:?set the installation scope}"
```

The native plugin includes all nine skills. Start a new Claude Code session and invoke `/devnorm:devnorm`. If you need a different scope, see the [Claude Code installation guide](https://code.claude.com/docs/en/plugins/install#choose-an-install-scope).

### Replace the former DevNorm marketplace

Keep the original Claude configuration. Use each existing installation and registration scope when migrating or removing the old plugin and marketplace. Add the new marketplace using the install command above, then switch the plugin.

```sh
claude plugin disable devnorm@devnorm-local --scope "${devnorm_install_scope:?set the recorded installation scope}"
claude plugin install devnorm@devnorm --scope "${devnorm_install_scope:?set the recorded installation scope}"
claude plugin list
```

After the new ID and version are confirmed, remove the old plugin with its data retained. Remove the old marketplace only after checking that it has no remaining installations.

```sh
claude plugin uninstall devnorm@devnorm-local --scope "${devnorm_install_scope:?set the recorded installation scope}" --keep-data
claude plugin marketplace remove devnorm-local --scope "${devnorm_market_scope:?set the recorded registration scope}"
```

If the new installation fails or the version does not match, inspect `claude plugin list`. If the new ID is active, disable it in the same scope with `claude plugin disable devnorm@devnorm --scope "${devnorm_install_scope:?set the recorded installation scope}"` before restoring the old ID with `claude plugin enable devnorm@devnorm-local --scope "${devnorm_install_scope:?set the recorded installation scope}"`. [Claude Code marketplace management](https://code.claude.com/docs/en/plugins/install#manage-marketplaces)

## Verify installation

- For the Skills CLI, run `npx skills list` from the project. Add `--global` if you chose user scope.
- For Claude Code, run `claude plugin list` and check for `devnorm@devnorm` at version `4.0.0`.
- In a fresh session, invoke `devnorm`. Use the host’s loading record to check the actual path and version. When only the path is available, compare the files there with the trusted release manifest. If only the name is visible, record discovery and leave the loaded version unverified.

If you see duplicate skills, check whether the client has both a native plugin and a standalone installation. Keep the route you want to manage.

## Upgrade a project to 4.0

Record the current tag, selected skills and installation scope. Identify which repository hooks and CI checks block integration. Keep approved gates in force. Use the [project adoption template](skills/devnorm/assets/templates/project-adoption.md) to register the affected actions, evidence, owners and shared budget.

Try one real task. A reversible change to the core user journey still gets prior design review. Close supplemental testing when a metric gap is explained and no behavior is missing. If the investigation runs out of budget with evidence missing, pause it and name the missing evidence and owner. Both outcomes keep the failing gate in force.

When the project approves the switch, install the new tag in the same scope, update its recorded standard version, and verify the loaded skill in a fresh session. To roll back, reinstall the recorded previous tag with the original scope and skill selection, restore the project's previous standard reference, and verify the loaded version again.

## Update or uninstall

For the Skills CLI, rerun the install command with the new [published tag](https://github.com/samuelj1519/devnorm-kit/tags). Choose the original clients and scope. To remove DevNorm skills, run `npx skills remove` and select the entries you installed. Add `--global` if you chose user scope.

For Claude Code, check the marketplace's tag before updating. For removal, use the **Installed** tab in `/plugin` and select the scope where you installed DevNorm. [Claude Code plugin management](https://code.claude.com/docs/en/plugins/install#manage-installed-plugins)

The individual skill lists any tools it needs. State modeling, for example, uses Java, a TLC JAR, and Bun or a compatible Node.js runtime.
