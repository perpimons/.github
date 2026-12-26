# ![Perpimons](https://raw.githubusercontent.com/perpimons/.github/main/profile/perpimons-wordmark.webp)

Hatch a pet in the Night Hatchery and try a simulated trade at its desk.

[**Play as a guest**](https://perpimons.com/game.html) ·
[**Verify launch status**](https://perpimons.com/verify) ·
[**Check the Solana mint**](https://perpimons.com/#token)

## Practice now

If you’re [eligible and 18 or older](https://perpimons.com/terms.html#eligibility), choose **Play as guest**.
Tap the egg, name your pet and open the PC. In **Practice**, place a simulated order using Phoenix prices
or sample data and check its receipt. You can do all of this without a wallet or a deposit.
Practice orders carry no fees, earn no tokens and never reach the exchange.

Guest progress stays in this browser. You can sign in with a Solana wallet to save across devices.
The Live tab is a read-only view of your Phoenix account. Live orders, token purchases in the game and
reward claims are closed.

> **Check the full mint address on [perpimons.com](https://perpimons.com/#token).** Anyone can copy a
> name or logo. If the site cannot confirm an address, wait. A verified mint alone does not fund rewards
> or open trading, purchases or claims.

## Planned live game on Solana

- **Hatch.** A pet follows one Phoenix portfolio. Its health reflects the distance to liquidation.
  A qualifying liquidation ends its run. Hatching costs account rent and a network fee in SOL.
- **Trade.** Each fill routed through Perpimons would add 1 basis point (0.01%) to Phoenix fees,
  including on days without rewards. Trading can lose money.
- **Survive.** The proposed 100 million token reserve is unfunded. A qualifying pet could share a
  funded day’s pool once results are final. The daily limit is 500,000 tokens across all pets.
  [Unfunded days pay nothing](https://perpimons.com/#mining).
- **Customize.** A game-token skin purchase burns its price and equips the skin. A one-time lineage
  burn records a share from the preceding fallen pet. It adds no levels or rewards. Hatching and
  claiming require no game-token burn.

Phoenix trading is unavailable to anyone located in, resident in or a citizen of the United States,
Canada or the United Kingdom. Sanctions and other [Phoenix restrictions](https://www.phoenix.trade/terms-of-service)
also apply.

## Verify the practice release

On 26 December 2026 we checked 14 browser files against the
[release manifest](https://perpimons.com/release.json). The
[copy on GitHub](https://github.com/perpimons/.github/blob/main/profile/practice-2026-12-26.json)
records their SHA-256 hashes for that release. Choose **Compare files** on the
[verification page](https://perpimons.com/verify) and compare the manifest with the dated copy.
A later release can change the hashes. Matching files do not establish server behavior or an audit.

The Phoenix [trader creation](https://explorer.solana.com/tx/33roGEu4yc4FH1FjPhjrPuU3ickXPyg65JfrFpDnXMh8kiA51ZziYBBPrzHuaCrTT7NWDMeNt6aUZxFvnd9Zfpgg)
and [Flight registration](https://explorer.solana.com/tx/4ChxdVFTHTDvpyndnjfMHuodABvuEki7f4dUjVYF2zT2dxGVEG9HgtUhZbDkPijKH2V67KWFrzaMHz3yG45harWd)
are public on Solana. Registration gives the builder no authority to trade from a player’s wallet.
The game program still needs deployment and independent review. There is no funded reward pool.

### Solana build candidate · 26 December 2026

We built the same 404,272-byte SBPF v3 file on arm64 macOS and x86-64 Linux. Both builds used
Agave 3.1.13, platform tools v1.58 and the same pinned target libraries. We compared the entire
file. These hashes identify the private build inputs and output. They cannot establish an external
audit or an on-chain deployment. The source archive is still private.

| File | SHA-256 |
| --- | --- |
| Program | `061f97d95b9d0a9601d22c5d14b5de1729fe597d1656f12f72aca1fbaa4b4a7e` |
| Source archive | `391c1d680e4304377931e6b8cfdf4037e850746653edb8dee89fa6938ba9613a` |

## Code and support

The [contracts](https://github.com/perpimons/contracts) and [SDK](https://github.com/perpimons/sdk)
repositories preserve the earlier EVM implementation. Their code, test results and example addresses
do not establish a Solana deployment. Use the [verification page](https://perpimons.com/verify) to
check what is available and which steps remain.

[Get help](https://github.com/perpimons/.github/blob/main/SUPPORT.md) ·
[Report a security issue privately](https://github.com/perpimons/.github/blob/main/SECURITY.md) ·
[Contribute](https://github.com/perpimons/.github/blob/main/CONTRIBUTING.md)

Perpimons is independent of Phoenix, Ellipsis Labs and the Solana Foundation.
