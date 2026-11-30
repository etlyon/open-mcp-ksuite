This code was written with the help of generative AI tools and reviewed by ETLYON. It is intended for professional use; test it in your environment before production. Provided as is, without warranty.

# open-mcp-ksuite

Your AI assistant reads your kSuite mail and calendar, writes drafts and keeps your events up to date, as you, with your own rights. It works with Claude, ChatGPT, Le Chat, eBot and other assistants that can add a connector by its address.

**Good to know first**

- **Nothing is sent by default.** Mail stays a draft in your kSuite, and nobody is invited. Mail and invitations leave only if whoever runs the connector lists the mail domains they may go to (`send_recipient_domains`).
- **It asks you first.** Where sending is on, sending a mail, inviting people and deleting an event always wait for your yes, and the question shows what goes out and to whom. Moving mail asks too.
- **Only your own mailbox.** You connect with a token you make in Infomaniak and can delete there at any time.

## What your assistant can do

| | Yes | Asks you first | Never |
|---|---|---|---|
| Mail | list, search and read messages and attachments; save drafts; mark and star | send; move | send from another mailbox |
| Calendar | list and read events; create and change events (nobody is e-mailed) | invite people; delete an event | |

## Use ETLYON's hosted copy

**Today it accepts only organizations ETLYON has added.** If yours is not one of them, it refuses your account: run your own copy (below). The hosted copy sends nothing: it only saves drafts.

1. In your assistant, add a connector with this address: `https://ksuite.apps.etlyon.ai/mcp`. Where to click in each assistant: [docs/assistants.md](docs/assistants.md).
2. A page opens. Click **Open Infomaniak**, sign in, and create a token with `user_info`, `workspace:mail` and `workspace:calendar`. Infomaniak shows it only once: copy it.
3. Paste it on the page and click **Connect**.

To stop: remove the connector in your assistant, then delete the token in Infomaniak (Manager › API tokens). The connector cannot delete it for you.

## Run your own

One Docker command behind your own https address: [docs/run-your-own.md](docs/run-your-own.md).

## Security

- Your token is stored encrypted; only your assistant's live sign-in can open it. A copy of the disk or of a backup opens nothing. No chat content is kept.
- The connector talks to two Infomaniak addresses only: `api.infomaniak.com` and `mail.infomaniak.com`. Mail uses the interface of Infomaniak's own mail connector, which Infomaniak does not document publicly.
- The code reviewed and the code published are the same version: **0.2.0**. What was checked: [SECURITY_REVIEW.md](SECURITY_REVIEW.md). How it protects you, and how to report a problem privately: [SECURITY.md](SECURITY.md).

## Licence

AGPL-3.0-or-later ([LICENSE](LICENSE)). Libraries and sources: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Not affiliated with Infomaniak.
