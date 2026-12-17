# Contributing

Questions, bug reports and ideas are welcome, in English or Czech. Please follow the [code of conduct](CODE_OF_CONDUCT.md). For accessibility feedback, see [ACCESSIBILITY.md](ACCESSIBILITY.md).

- **Bug or idea:** open an [issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues). Say what you did, what you expected and what happened. Leave out personal data.
- **Security problem:** do not open an issue, follow [SECURITY.md](SECURITY.md).
- **Change:** pull requests are switched off in this repository, so propose a change in an [issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues). Say what should change and why, one thing per issue. You may attach code to the issue as a patch.

## What a change needs

- Code: plain JavaScript modules for Node.js 20 or newer, no build step and no new dependency without a reason.
- Tests: every new or changed behaviour comes with an automated test. Run them before you attach the patch:

  ```sh
  cd example-server
  npm ci --ignore-scripts
  npm test
  ```

- The example never sends an inquiry to the hotel. A change that breaks this rule is not accepted.
- Never call `send_inquiry` on the live server to test. It sends a real inquiry.

By proposing a change you confirm that you may license it and that you license it under AGPL-3.0-only with the terms in [NOTICE.md](NOTICE.md).
