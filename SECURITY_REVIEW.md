# Security review

Version **0.3.0** adds an explicit Everyone recipient setting and an optional expected sender check. Confirmation still applies to sending, inviting and deleting an event. The review findings below describe the earlier releases.

Version `0.2.3` lets the operator open the account or server list for an exact assistant callback. Tests exercise the configured callback, a different callback on the same host, and access after removing the opt-in.

The findings and automated results below cover the earlier `v0.2.2` release.

## Result

One independent source review checked the sign-in fix in 0.2.0. Its complete findings list is kept separately; findings outside this release are planned for 0.2.x. The earlier independent reviews were on the code before it.

Automated checks on this version:

- Tests: **99 run; 96 passed; 3 skipped**. The skipped tests need a real account.
- `pip-audit` on the exact, hash-locked libraries: **no known vulnerabilities**.
- Semgrep, the free Python and secrets rules: **0 findings**.
- gitleaks on the complete history: **0 leaks**.
- Every library, and the tool that packs the code, is locked by hash; the container installs them with `--require-hashes --no-deps`, its base images are taken by digest, and it runs as uid 10001.

## What was looked at

- The sign-in (OAuth 2.1), the assistants' identities and redirect addresses; Infomaniak tokens are never passed on to an assistant.
- The connector calls only the two fixed Infomaniak addresses; the account and recipient lists are checked again on each call they apply to.
- Read, write and send rights, the per-account policy, sizes, timeouts and rate limits are enforced by the connector, not by instructions to the assistant.
- Tokens are encrypted at rest with a key that only the live sign-in opens. Logs and error pages contain no token and no message text.
- PDF, office and OpenDocument text is extracted in a child process with limits on input, expansion, output, CPU, memory and time.
- Sending, inviting and deleting an event need the person's own confirmation; with no recipient list, mail stays a draft.

## What remains with whoever runs it

End https at a maintained reverse proxy; expose only the public https address; keep the container and the host up to date; protect and back up the data volume; choose the mailbox and recipient domains deliberately; read the changes before you update. No particular proxy, firewall, host or assistant subscription was reviewed.

Report a suspected problem privately, as [SECURITY.md](SECURITY.md) says.
