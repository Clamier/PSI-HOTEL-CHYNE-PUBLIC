# Contributing

Questions, bug reports and ideas are welcome, in English or Czech.

- **Bug or idea:** open an [issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues). Say what you did, what you expected and what happened. Leave out personal data.
- **Security problem:** do not open an issue, follow [SECURITY.md](SECURITY.md).
- **Change:** open a pull request against `main`. Keep it to one thing and say why it is needed. The licence allows no other changed versions, see [NOTICE.md](NOTICE.md).

## What a change needs

- Code: plain JavaScript modules for Node.js 20 or newer, no build step and no new dependency without a reason.
- Tests: every new or changed behaviour comes with an automated test. Run them before you send the change:

  ```sh
  cd example-server
  npm ci --ignore-scripts
  npm test
  ```

- The example never sends an inquiry to the hotel. A change that breaks this rule is not accepted.
- Never call `send_inquiry` on the live server to test. It sends a real inquiry.

By sending a change you confirm that you may license it, and you give Psí hotel Chýně a free and permanent right to use, change, publish and license it. It is then published here under the PolyForm Strict License 1.0.0 with the terms in [NOTICE.md](NOTICE.md).
