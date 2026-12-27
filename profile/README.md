# ![Perpimons](https://raw.githubusercontent.com/perpimons/.github/main/profile/perpimons-wordmark.webp)

Hatch a practice pet in the Night Hatchery or trade SOL-PERP on Phoenix with your own wallet.

[**Play as a guest**](https://perpimons.com/game.html) ·
[**Read the player guide**](https://perpimons.com/hatch#terminal) ·
[**Check the Solana mint**](https://perpimons.com/token#mint)

## Practice now

If you’re [eligible and 18 or older](https://perpimons.com/terms.html#eligibility), choose **Play as guest**.
Tap the egg, name your pet and open the PC. In **Practice**, place a simulated order using Phoenix prices
or sample data and check its receipt. You can do all of this without a wallet or a deposit.
Practice orders carry no fees, earn no tokens and never reach the exchange.

Guest progress stays in this browser. You can sign in with a Solana wallet to save across devices.

## Trading with real funds

Eligible adults can sign in with a single MetaMask Solana account, open the PC and choose
**Terminal → Live → SOL-PERP**. Other wallets can use the read-only account view. Use your own USDC
for collateral and SOL for fees and any registration rent. Review and sign every action separately.
The desk supports registration, deposit, long or short entry, full reduce-only exit and withdrawal.
Check current availability in the game. If the desk cannot manage your position, use [Phoenix](https://www.phoenix.trade/trade).

Leverage can cause liquidation and loss of your collateral. Each routed fill costs **0.01%** in addition
to Phoenix fees. Trades earn no Perpimons rewards. No game token is required.

> **Check the full mint address on [perpimons.com](https://perpimons.com/token#mint).** Anyone can copy a
> name or logo. If the site cannot confirm an address, wait. A verified mint alone does not fund rewards
> or open purchases or claims.

## Planned on-chain pets and rewards

- **Hatch.** A pet follows one Phoenix portfolio. Its health reflects the distance to liquidation.
  A qualifying liquidation ends its run. The player pays account rent and a network fee in SOL.
- **Survive.** The proposed 100 million token reserve is unfunded. A qualifying pet could share a
  funded day’s pool once results are final. The daily limit is 500,000 tokens across all pets.
  The [first 30 days](https://perpimons.com/rewards#epochs) would share 10 million tokens under
  the proposed schedule. Each day needs its own approval. Unfunded days pay nothing. Players pay
  the claim fee and any required account rent in SOL.
- **Customize.** A game-token skin purchase burns its price and equips the skin. A one-time lineage
  burn records a share from the preceding fallen pet. It adds no levels or rewards. Hatching and
  claiming require no game-token burn.

Phoenix trading is unavailable to anyone located in, resident in or a citizen of the United States,
Canada or the United Kingdom. Sanctions and other [Phoenix restrictions](https://www.phoenix.trade/terms-of-service)
also apply.

## Release records

The [game manifest](https://perpimons.com/release.json) lists SHA-256 hashes for 22 browser files.
Compare it with the [current trading release](https://github.com/perpimons/.github/blob/main/profile/desk-2026-12-27-r3.json).
The game checks each signed transaction against its receipt and waits for balances to catch up with finality.
The [previous trading release](https://github.com/perpimons/.github/blob/main/profile/desk-2026-12-27-r2.json) is archived.
The [first trading release](https://github.com/perpimons/.github/blob/main/profile/desk-2026-12-27.json) is archived.
The [earlier practice snapshot](https://github.com/perpimons/.github/blob/main/profile/practice-2026-12-27.json) is also available.
The [first](https://github.com/perpimons/.github/blob/main/profile/practice-2026-12-26.json) and
[second](https://github.com/perpimons/.github/blob/main/profile/practice-2026-12-26-r2.json) snapshots from 26 December remain available.
These hashes cover the listed files only.

The Phoenix [trader creation](https://explorer.solana.com/tx/33roGEu4yc4FH1FjPhjrPuU3ickXPyg65JfrFpDnXMh8kiA51ZziYBBPrzHuaCrTT7NWDMeNt6aUZxFvnd9Zfpgg)
and [Flight registration](https://explorer.solana.com/tx/4ChxdVFTHTDvpyndnjfMHuodABvuEki7f4dUjVYF2zT2dxGVEG9HgtUhZbDkPijKH2V67KWFrzaMHz3yG45harWd)
are public on Solana. Registration gives the builder no authority to trade from a player’s wallet.
The game has no funded reward pool. On-chain hatching, token purchases and claims remain closed.

### Solana mainnet · 26 December 2026

The [game program](https://explorer.solana.com/address/5ofHgNGZEDosxkvUYfbnZnMJVpzPyAz6LXrz2eEyH8PW) deployed at
[slot 486354022](https://explorer.solana.com/block/486354022). The [deployment transaction](https://explorer.solana.com/tx/5pf7vgHX6U5WmxupFjwJgTNrJ3B6cEBNT66K5dwPJzZ1rsecoWP1QHy4hFVhnXjxDjhcwxNN8pZYWmDH3nFrAd7a)
also transferred upgrade authority to the [admin vault](https://explorer.solana.com/address/CwVLMgNCosoaWc7RR4CvJGBF1gFgDx8X6zfJoqANtrct).
The admin multisig requires two of three approvals and a 48-hour delay. Game initialization and an independent
security review remain outstanding.

We compared every byte of the deployed program against the 436,336-byte SBPF v3 file built on arm64 macOS
and x86-64 Linux. Both builds used Agave 3.1.13, platform tools v1.58 and the same pinned target libraries.
The source archive remains private.

| File | SHA-256 |
| --- | --- |
| Program | `8ef5d5877a8db364da8cfcebc8a6cedc65e5acac461f99aa732829c8d805e5c4` |
| Source archive | `abf1bee0a794163e4d0eed0207d64146db686195614ba2c7e7cc56af4836cabe` |

## Code and support

The [contracts](https://github.com/perpimons/contracts) and [SDK](https://github.com/perpimons/sdk)
repositories preserve the earlier EVM implementation. Their code, test results and example addresses
do not establish a Solana deployment. Use the [fees and deployment guide](https://perpimons.com/stats#fees) to
check what is available and which steps remain.

[Get help](https://github.com/perpimons/.github/blob/main/SUPPORT.md) ·
[Report a security issue privately](https://github.com/perpimons/.github/blob/main/SECURITY.md) ·
[Contribute](https://github.com/perpimons/.github/blob/main/CONTRIBUTING.md)

Perpimons is independent of Phoenix, Ellipsis Labs and the Solana Foundation.
