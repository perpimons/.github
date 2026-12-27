# Contributing to Perpimons

This repository holds the [Perpimons player guide and release records](profile/README.md),
community policies and the [site checks](.github/workflows/uptime.yml).

## Report an issue

Search [existing issues](https://github.com/perpimons/.github/issues) before opening a new one.
For a broken link or a problem in the guide, include the page URL and what you expected to find.
For a game bug, include the steps to reproduce it and whether you used Practice or Live.

Report wallet, account or fund risks privately using the [security policy](SECURITY.md).
Keep personal information, recovery phrases and private keys out of reports.

## Propose a change

1. For a substantial change, open an issue first to agree on the scope.
2. Fork this repository and branch from `main`. Keep the change focused.
3. Preview edited Markdown and check the links. For a new release, compare the snapshot with the
   [served manifest](https://perpimons.com/release.json) and preserve earlier release records.
4. For site checks, validate the workflow with `actionlint` and describe how you tested it.
5. Open a pull request with the reason for the change, how you verified it and any related issue.

A maintainer reviews outside contributions. We squash-merge pull requests into `main`.

Contributions follow the [MIT license](LICENSE) and our [code of conduct](CODE_OF_CONDUCT.md).
