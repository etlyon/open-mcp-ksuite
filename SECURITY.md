# Security

## Reporting a problem

Please report security problems **privately** to **contact@etlyon.com**, not in a public issue. We answer within a few working days and credit reporters who wish it.

## How it protects you

- **Two addresses only.** The connector calls `api.infomaniak.com` and `mail.infomaniak.com`, over https on port 443, and nothing else on your behalf. The address behind each name must be public; the connection goes to the checked address with the real name for TLS, so DNS cannot change in between. No redirects are followed and no proxy settings are read from the environment.
- **No master key.** Each connection's token is encrypted with its own random key, stored only wrapped by that connection's live sign-in (kept only as hashes) or, while you sign in, by a key in your browser's cookie. A copy of the database, the disk or a backup opens nothing. Thirty days without use, and the token can no longer be opened; it is then deleted.
- **Sign-in.** OAuth 2.1 with PKCE (S256), exact redirect addresses, each sign-in bound to one connector address, `iss` on every authorization response, one-time codes, rotating refresh tokens with reuse detection, revocation = disconnect. An assistant the connector does not know shows its return address and must be explicitly allowed; the operator can refuse such assistants entirely.
- **Pages.** No script; strict Content-Security-Policy; no framing; a CSRF token, a browser-bound cookie and a same-site check on every form.
- **Only your own mailbox.** It is chosen when you connect (the one with your account's address, else the only one, else the one marked primary). No tool takes a mailbox, so another one is never reached.
- **Sending is closed by default.** The installer can permit specific recipient domains or Everyone. Mail, invitations and cancellations follow that choice. Sending, inviting and deleting an event still require the assistant’s confirmation.
- **Your yes.** Sending, inviting and deleting an event run only after your own answer in the assistant's confirmation form. An assistant that cannot ask you cannot run them.
- **Attachments travel only as bytes.** No tool reads a file from the connector's machine (a test scans the source to keep it so). Documents are read in a short-lived process with limits on size, memory and time.

## What to know before you run it

- **Updates run code, and only signed code.** Each release carries `release.txt` (this connector, the release, the commit of its files, the digest of its image) and a signature of it. `./update.sh` checks that signature with `release-key` or the temporary `release-key.next` during a key change, follows stable releases in order, and takes exactly the signed commit and image. No signature, a wrong one, or files that are not the signed ones: nothing is changed, what runs goes on, and the reason is in `update.log`. The signing key is not on GitHub, so whoever takes over the GitHub account can neither update your server nor put an older release back. Before a release is signed, its image is built a second time elsewhere and compared file by file.
- **What the signature does not protect.** A stolen signing key. A fault in code we signed ourselves: the review is what checks the code. Your first install: it trusts the key in the files you cloned, so a GitHub account already taken over at that moment could give you another key. Somebody who can only keep new releases from reaching you. If you want to read a release first, leave the weekly check off.
- Mail, events and attachments are untrusted data, not instructions. A model that read hostile text can still ask for an ordinary change that can be undone; scopes and the per-account policy narrow what it may change.
- Rate limits are counted in one process. A second worker does not share them.
- A hostile document can cost its full time and memory limit once per call.
- Deleting the connection does not delete the token: no Infomaniak interface lets a token delete itself. Delete it in Infomaniak (Manager › API tokens).
- Someone who adds a look-alike connector address and pastes a token there gives that token away. Check the address of the page and the assistant it names.
