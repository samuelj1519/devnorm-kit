# Contributing

This repository distributes accepted DevNorm releases. Workflow and skill source belongs in [samuelj1519/devnorm](https://github.com/samuelj1519/devnorm). The generated package remains English; its Chinese writing resources retain their original language.

## Check a checkout

Use Git, Make, and Python 3.11 or newer. No Python dependencies or package installation are required.

```sh
git clone https://github.com/samuelj1519/devnorm-kit.git
cd devnorm-kit
make check
```

The verifier checks bytes, executable modes, checksum coverage, accepted release identity, skill names, entry links, invocation policies, and plugin versions. Tests exercise corruption, extra runtime files, unsafe paths, symlinks, and exact release reconstruction. These checks do not prove that a running client has loaded a skill.

## Change and review

Keep `main` as the only long-lived branch. Work from current `main` in a temporary branch or isolated checkout. Keep changes focused and use descriptive commits such as `chore(repo): add delivery validation`. Run `make check` on the exact combination and inspect `git diff` and `git diff --cached` before committing. Formal tasks require independent review of the complete candidate. Merge completed work directly into `main` without a pull request, following the configured remote rules. When authorized to clean up, remove only merged, unreferenced branches. Keep branches with unique commits or records. Check authorization separately for local commits, merges and pushes.

Edit root `README.md`, root `INSTALL.md`, and other repository-owned documentation in this repository. The exporter owns every path in `.devnorm-files.json`, including the accepted documentation copies in `docs/generated/`. Regenerate those files from an accepted source release. Each helper includes the resources needed for independent installation.

## Refresh a generated release

To prepare a candidate, archive its acceptance record or publish matching tags, follow the [source delivery procedure](https://github.com/samuelj1519/devnorm/blob/main/design/技能交付/21-能力包交付流程.md). The source exporter reads the accepted snapshot and synchronizes the registered files into this checkout. See [export ownership and recovery](docs/HASH-SCOPE.md) for locally edited files, interrupted exports and original document bytes.

After export, record the delivered version, source candidate, acceptance record and artifact identity in [the delivery record](docs/DELIVERY.md). Prepare any authorized updates to the repository-owned guides, then run `make check` on the exact combination intended for `main`. Review, acceptance and integration can cite that same trusted result while the baseline, tree and check inputs still match. Follow [distribution maintenance](docs/MAINTENANCE.md) to reconstruct a released package and the [installation guide](INSTALL.md) to verify client loading.
