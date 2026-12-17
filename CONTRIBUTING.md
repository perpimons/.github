# Contributing to Perpimons

Thanks for helping. This guide applies to every open-source repository in the Perpimons organization:
[contracts](https://github.com/perpimons/contracts) and [sdk](https://github.com/perpimons/sdk).

## Before you start

- **Security issues** never go in a public issue. Follow the [security policy](SECURITY.md).
- **Bugs:** search existing issues first, then open one with the bug report form.
- **Changes beyond a small fix:** open an issue describing the problem and your approach before writing code. Changes
  to reward rules, contract behavior or anything that affects funds need a maintainer's agreement on the issue before
  you write code.

## Development

Each repository's README lists its requirements and the commands to build and test it. In short:

| Repository | Setup | Checks |
|---|---|---|
| contracts | `bun install` | `forge build` and `forge test` |
| sdk | `bun install` | `bun run typecheck` and `bun test` |

## Pull requests

1. Fork the repository and branch from `main`.
2. Keep the change focused. Separate refactoring from behavior changes.
3. Add or update tests for every change in behavior. Contract changes need tests that show both the intended path and
   the failure cases.
4. Update the documentation the change affects.
5. Make sure the checks above pass locally. CI runs them again on every pull request.
6. Describe what changed and why, and link the issue it addresses.

Write commit messages in the imperative mood ("Fix claim deadline check"), with a short subject line and a body when
the reason is not obvious.

Every change goes through a pull request and must pass CI before it is squash-merged. A maintainer reviews every outside contribution.

## License

By contributing, you agree that your contributions are licensed under the repository's MIT license.

## Code of conduct

Everyone taking part is expected to follow our [code of conduct](CODE_OF_CONDUCT.md).
