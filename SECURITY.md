# Security policy

Perpimons will pay player rewards and, for players who enable medicine, hold a trading permission on their
Hyperliquid account. We handle every report privately.

## Reporting a vulnerability

Report privately through GitHub's private vulnerability reporting on the affected repository (the **Security** tab,
then **Report a vulnerability**), or by email to security@perpimons.com. Please do not open a public issue, pull
request or discussion about a vulnerability.

Include:

- the affected repository, component and commit, or the URL for perpimons.com;
- what an attacker could do, and under which conditions;
- steps, a script or a failing test that reproduces it.

We aim to acknowledge a report within three business days and to share our assessment within ten. We will keep you
updated while we work on a fix, coordinate the disclosure date with you and credit you in the advisory unless you
prefer otherwise.

## Scope

- [perpimons/contracts](https://github.com/perpimons/contracts): see its own [security policy](https://github.com/perpimons/contracts/blob/main/SECURITY.md) for contract-specific scope.
- [perpimons/sdk](https://github.com/perpimons/sdk): the SDK, the MCP server, the game rules and the Hyperliquid client.
- perpimons.com, and the Perpimons API once it is live.

Out of scope: Hyperliquid, Elysium and other third-party services; social engineering; physical attacks;
volumetric denial of service; reports from automated scanners without a demonstrated impact. Concerns about how a
privileged role is set up or operated are welcome at security@perpimons.com even when they are not vulnerabilities.

## Safe harbor

We will not pursue legal action against good-faith research that follows this policy, avoids privacy violations and
harm to players, and gives us reasonable time to fix an issue before disclosure. Test on local or forked chains and
on accounts you own.

There is no paid bug bounty program at this time.
