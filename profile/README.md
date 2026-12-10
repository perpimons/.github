<p align="center">
  <img src="https://raw.githubusercontent.com/perpimons/.github/main/profile/banner.jpg" alt="Perpimons. Your Hyperliquid account, as a pet. Keep it alive." width="100%">
</p>

# Perpimons

**Your Hyperliquid account, as a pet.**

Each Hyperliquid account can raise one Perpimon at a time. Its health follows your margin and its mood follows your
drawdown. Keep the account alive and trading and your pet levels up and can earn a share of each day's rewards. Get
liquidated and it goes down, leaving a soulbound relic on-chain. A new egg can hatch 24 hours later.

> **Pre-launch.** Perpimons is not live and its token has not launched. When it does, check its contract address on
> [perpimons.com](https://perpimons.com). Until then, any token presented as ours is not.

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/perpimons/.github/main/profile/architecture-dark.png">
  <img src="https://raw.githubusercontent.com/perpimons/.github/main/profile/architecture-light.png" alt="Your account trades on Hyperliquid through the Perpimons builder code. Perpimons reads public account data, settles daily points, has attesters sign the results and posts them to the contracts on Elysium, where you hatch your pet and claim rewards. If you enable medicine, Perpimons places protective stops on Hyperliquid." width="100%">
</picture>

- **Trade through Perpimons.** Orders go to Hyperliquid from the Perpimons app or SDK with the Perpimons builder code,
  a tag that adds a fee you approve once: planned at 0.03% on perp trades and spot sales, with none on spot buys. Your
  positions and funds stay in your own Hyperliquid account.
- **Stay alive to earn.** A day counts when the pet is alive, the account holds at least $100, keeps positions worth
  at least half its equity open for four hours and trades through Perpimons at least once. Points are the day's
  builder fees times a survival multiplier that rises from 1x on day one to 5x on day 90, with caps on unusually large
  days and very high leverage.
- **Claim each day's share.** Each day's reward budget is fixed before the day starts, and the rewards reserve can
  add at most 500,000 tokens to any day. Points are posted to Elysium, Kinetiq's layer 2 for Hyperliquid, after the
  day closes, and owners claim their share within 30 days. A day with no budget pays nothing.
- **No gas to play.** Hatching needs one signature from your Hyperliquid wallet and claiming needs none. Perpimons
  pays the Elysium gas for both.
- **Optional medicine.** Set a rule and Perpimons places reduce-only stops that rest on Hyperliquid itself. Medicine
  needs an agent key, held by Perpimons, that you approve on Hyperliquid. It can place and cancel orders on your
  account but cannot withdraw, and you can revoke it there at any time.

## Open source

| Repository | What is in it |
|---|---|
| [**contracts**](https://github.com/perpimons/contracts) | The Solidity contracts for pets, daily rewards, the rewards reserve, relics and cosmetics, with their full test suite. |
| [**sdk**](https://github.com/perpimons/sdk) | The game rules that score each day, a TypeScript SDK, an MCP server for AI agents and a Hyperliquid client. |

Both are MIT licensed. The services that read accounts and post results are not open source.

## What you can check

- **The rules.** Once live, each day's results will be published with their inputs: every pet's fees, exposure and
  account value. Anyone can recompute the points with the open-source rules, check them against the Merkle root (a
  single hash of every pet's points) posted on-chain, and check fees against Hyperliquid's public daily builder files.
  Exposure and account value come from Perpimons' own readings during the day and cannot be measured again afterwards.
- **The controls.** At launch Perpimons will hold every privileged role and publish its addresses: the attesters that
  sign daily results, the guardian that can pause the game and dispute results, and the admin of the 48-hour upgrade
  timelock. The [contracts README](https://github.com/perpimons/contracts#roles-and-their-powers) lists what each role
  can and cannot do, including what an upgrade could change.
- **The limits.** The contracts have not had an external audit and are not deployed. Addresses and any audit reports
  will be published here and on perpimons.com once they exist.

## Security

Please report vulnerabilities privately. See our [security policy](https://github.com/perpimons/.github/blob/main/SECURITY.md)
or email security@perpimons.com.

## Contributing

Issues and pull requests are welcome on the open-source repositories. Start with the
[contributing guide](https://github.com/perpimons/.github/blob/main/CONTRIBUTING.md) and our
[code of conduct](https://github.com/perpimons/.github/blob/main/CODE_OF_CONDUCT.md).

---

<sub>Perpimons is not affiliated with or endorsed by Hyperliquid or Kinetiq. Nothing here is financial advice, and
rewards are not guaranteed.</sub>
