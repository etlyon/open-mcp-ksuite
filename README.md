This code was written with the help of generative AI tools and reviewed by ETLYON. It is intended for professional use; test it in your environment before production. Provided as is, without warranty.

# open-mcp-ksuite

Your AI assistant reads your kSuite mail and calendar, writes drafts and keeps your events up to date, as you, with your own rights. It works with Claude, ChatGPT, Le Chat, eBot and other assistants that can add a connector by its address.

**Good to know first**

- **Nothing is sent by default.** Mail stays a draft in your kSuite, and nobody is invited. The installer can make exceptions for exact domains or choose Everyone. Every send, invitation and event deletion still needs confirmation.
- **It asks you first.** Where sending is on, sending a mail, inviting people and deleting an event always wait for your yes, and the question shows what goes out and to whom. Moving mail asks too.
- **Only your own mailbox.** You connect with a token you make in Infomaniak and can delete there at any time.

## What your assistant can do

| | Yes | Asks you first | Never |
|---|---|---|---|
| Mail | list, search and read messages and attachments; save drafts; mark and star | send; move | send from another mailbox |
| Calendar | list and read events; create and change events (nobody is e-mailed) | invite people; delete an event | |

## Install it

You need a server on the internet with port 443 open, and a domain name that points to it.

Set `allow_unlisted_targets = true` on a `[[assistant]]` entry with its exact HTTPS `redirect_uris` to exempt those callbacks from the mailbox-domain allowlist. The `send_recipient_domains` policy still applies.

### With your AI agent

Give this text to the coding agent on your server (Claude Code, Codex or any other). It installs the latest stable release, with https, and keeps it up to date.

```text
Install the open-mcp-ksuite connector on this server and keep it up to date.

Ask me only this:
1. Which domain name points to this server? (for example ksuite.example.org)
2. Where may mail go? Choose Draft (optionally name exact domains that
   may receive mail) or Everyone. If I skip this, use Draft with no exceptions.
   Invitations and cancellations follow the same setting.

Then do this, as root, and stop and tell me if a step fails:
- Check that Docker with its Compose plugin, git, curl and ssh-keygen are
  here. Install what is missing, from the system's packages or Docker's own
  instructions.
- Clone https://github.com/etlyon/open-mcp-ksuite into /opt/open-mcp-ksuite and
  work in that folder.
- Copy config.example.toml to connector.toml, readable by everyone. Set
  public_url to https://<my domain>. For Everyone, set send_recipient_domains
  to "*". For Draft, leave [] unless I listed exact domains, then use
  send_recipient_domains = ["..."].
- If nothing listens on port 443, write a file .env with these two lines:
  DOMAIN=<my domain>
  COMPOSE_PROFILES=caddy
  If Nginx or Caddy already listens there, add one site for my domain to it,
  as docs/run-your-own.md shows, and leave its other sites as they are.
- Run ./update.sh. It takes the latest stable release, starts it and checks it.
- Run ./update.sh --weekly. Every week it looks for a newer stable release,
  installs it and checks it; if the check fails, the version before comes back.
- Check that https://<my domain>/healthz answers
  {"status":"ok","app":"ksuite"} and that a POST to https://<my domain>/mcp
  without a sign-in answers 401.
- Tell me the address to add in my assistant, https://<my domain>/mcp, and
  everything you changed outside that folder.

Do not:
- ask for, show or store a password, token or key. None is needed here: each
  person signs in later, in their own browser.
- open any port other than 443.
- change anything outside that folder, except Docker and the tools above if
  they were missing, the one site, and the weekly check.
```

### By hand

```sh
sudo git clone https://github.com/etlyon/open-mcp-ksuite /opt/open-mcp-ksuite
cd /opt/open-mcp-ksuite
sudo cp config.example.toml connector.toml
sudoedit connector.toml                    # set public_url and choose Draft or Everyone as described below
printf 'DOMAIN=ksuite.example.org\nCOMPOSE_PROFILES=caddy\n' | sudo tee .env >/dev/null
sudo ./update.sh                          # the latest stable release, started and checked
sudo ./update.sh --weekly                 # a weekly check for a newer one
curl https://ksuite.example.org/healthz
```

**Where may mail go?** Leave `send_recipient_domains = []` for Draft, list exact domains for Draft with exceptions, or set `send_recipient_domains = "*"` for Everyone. If you skip this, Draft is already set. Invitations and cancellations follow the same choice.

The last line answers `{"status":"ok","app":"ksuite"}`. Every setting, your own Nginx or Caddy, building from source and how updates work: [docs/run-your-own.md](docs/run-your-own.md).

### With APT

Debian and Ubuntu can install it from this repository. One command adds the repository. A later system update brings a newer release.

```sh
curl -fsSL https://etlyon.github.io/open-mcp-ksuite/open-connectors.asc | sudo tee /usr/share/keyrings/open-connectors.asc >/dev/null && printf '%s\n' 'deb [signed-by=/usr/share/keyrings/open-connectors.asc] https://etlyon.github.io/open-mcp-ksuite stable main' | sudo tee /etc/apt/sources.list.d/open-mcp-ksuite.list >/dev/null
sudo apt-get update
sudo apt-get install open-mcp-ksuite
```

## Use it

1. In your assistant, add a connector with this address: `https://ksuite.example.org/mcp` (your own name). Where to click in Claude, ChatGPT and Le Chat: [docs/assistants.md](docs/assistants.md).
2. A page opens. Click **Open Infomaniak**, sign in, and create a token with `user_info`, `workspace:mail` and `workspace:calendar`. Infomaniak shows it only once: copy it.
3. Paste it on the page and click **Connect**. Then ask your assistant, for example, "What is on my calendar tomorrow?"

To stop: remove the connector in your assistant, then delete the token in Infomaniak (Manager › API tokens). The connector cannot delete it for you.

## Rather not run it yourself?

ETLYON can set it up for you: write to contact@etlyon.com.

## Security

- Your token is stored encrypted; only your assistant's live sign-in can open it. A copy of the disk or of a backup opens nothing. No chat content is kept.
- The connector talks to two Infomaniak addresses only: `api.infomaniak.com` and `mail.infomaniak.com`. Mail uses the interface of Infomaniak's own mail connector, which Infomaniak does not document publicly.
- Each release is signed, and an update takes only a release signed with this key: `ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIBlpK+k6DYFEwD2PgGZlohvGNNxM9wvs88nk+Me1ANJN`.
- Version **0.3.0** adds the Draft or Everyone choice at setup. The connector keeps its confirmation for each send. [SECURITY_REVIEW.md](SECURITY_REVIEW.md) records the review scope.

## Licence

AGPL-3.0-or-later ([LICENSE](LICENSE)). Libraries and sources: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Not affiliated with Infomaniak.

The other ETLYON connectors: [open-mcp-odoo](https://github.com/etlyon/open-mcp-odoo), [open-mcp-nextcloud](https://github.com/etlyon/open-mcp-nextcloud).
