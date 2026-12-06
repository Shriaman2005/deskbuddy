# Contributing to Chip

You can help by testing Chip on your setup, reporting a bug, improving the docs, sharing a skin, or submitting a fix or feature.

## Find something to work on

- **Test Chip.** Follow the [installation guide](README.md#installation) on your setup. Useful checks include fresh install, phone pairing, reconnection after sleep or a network drop, and whether updates preserve settings and pairing. Share successful tests on any issue asking for them.
- **Improve the docs or fix a small bug.** Open a pull request with the change and how you checked it.
- **Propose a feature or a larger change.** [Open an issue or comment on an existing one](https://github.com/Shriaman2005/deskbuddy/issues) first. Describe what it would do for users and how you can test it. See the [platform comparison](README.md#what-works-where) for current support.

## Report a bug

- Include your Chip version or commit, laptop OS and version, and phone model and Android version if relevant.
- List the steps to reproduce, what you expected, and what happened. Mention if the problem started after an update.
- For setup or connection issues, include relevant output from **Connections → Doctor**. Remove keys, pairing codes, tokens, and private details before posting.

[Open a bug report](https://github.com/Shriaman2005/deskbuddy/issues/new)

## Make and test a change

- The phone UI and skins live in [phone/www](phone/www). The laptop dashboard lives in [laptop/dashboard.html](laptop/dashboard.html).
- Laptop platform code lives in [laptop/platforms](laptop/platforms). Use the existing platform interface and capability flags when adding a platform feature.
- Pairing and reconnect logic live in [laptop/link.py](laptop/link.py). Updates live in [laptop/updates.py](laptop/updates.py).

The [developer notes](README.md#for-developers) explain how the phone and laptop connect. The [test and preview commands](README.md#useful-commands) and [CI workflow](.github/workflows/ci.yml) show the checks available. For changes that affect setup, pairing, or platform behavior, test the affected flow on the relevant OS or device if you have access to it.

Keep each pull request focused. Describe what changed, link the issue if there is one, and say what you tested and what you were unable to verify.
