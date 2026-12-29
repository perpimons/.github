# Perpimons on Solana

[Play in the Night Hatchery](https://perpimons.com/game) or open the
[Perpimons profile](profile/README.md) for the player guide, browser release hashes
and Solana deployment records. The [uptime workflow](.github/workflows/uptime.yml)
checks the site and compares the mint shown in the guide with the public mint record.

[**What changed in Perpimons**](CHANGELOG.md) · [Compare releases](#compare-releases)

**PERPI · Solana mint (CA)**

```
JCHnGeAnw9g44HfZvQVG8e82gJqRFzCYntu7ccf9pump
```

[Token guide](https://perpimons.com/token#mint) · [Solana Explorer](https://explorer.solana.com/address/JCHnGeAnw9g44HfZvQVG8e82gJqRFzCYntu7ccf9pump)

Compare the full address with the [public mint record](https://perpimons.com/token.json).
Anyone can copy a token name or logo.

## Compare releases

From a checkout of this repository, run [the release checker](tools/releases.py) with
Python 3.9 or newer. It uses only the standard library. The first command lists files
added, changed or removed between the two latest archived releases. The second checks
the live manifest and every listed file against the latest archive. For the city gallery,
room art, films and link preview, it uses the version in the game page.

```sh
python3 tools/releases.py
python3 tools/releases.py --live
```

To compare a specific pair offline, pass the two filenames from [the archive](profile/).

```sh
python3 tools/releases.py desk-2026-12-27-r21.json desk-2026-12-27-r22.json
```

A match covers the listed browser files only. It tells you nothing about server behavior
or the safety of a transaction.

## Community

- [Get help](SUPPORT.md) with the game or report a problem.
- [Report a security issue privately](SECURITY.md).
- [Contribute](CONTRIBUTING.md) to the guides, release records or site checks.
- Read the [code of conduct](CODE_OF_CONDUCT.md).
