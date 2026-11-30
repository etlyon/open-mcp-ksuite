# Run your own

You need a machine with Docker, and a public https address that points to it (a reverse proxy with a certificate).

## 1. Settings

Copy `config.example.toml` to `connector.toml` and set your own values. Nothing in this file is secret.

| Setting | What it is |
|---|---|
| `public_url` | Your public https address, for example `https://ksuite.example.org` (no path) |
| `source_url` | Where people find the source of the code you run. If you changed it, your own copy (AGPL, section 13) |
| `state_dir` | Where the connector keeps its database. Leave `/data` |
| `send_recipient_domains` | The mail domains mail and invitations may go to (exact, at most 20). **Empty: nothing is sent, mail stays a draft, nobody is invited** |
| `allowed_mail_domains` | Who may connect, by the domain of their mailbox. Empty: anyone |
| `other_assistants` | `false`: only the assistants the connector knows. `true`: any other one, after the person's explicit Allow |
| `denied_hosts` | Hosts the connector must never call |

## 2. Start

```sh
docker compose up -d --build
```

It listens on `127.0.0.1:8130` only, keeps its data in a named volume, and runs read-only, without extra rights. Put your reverse proxy with https in front of it. The connector trusts `X-Forwarded-For` and `X-Forwarded-Proto` only from the proxy you name with `--forwarded-allow-ips`: name that one exactly.

Check that it answers: `curl https://ksuite.example.org/healthz`

## 3. Connect

Add `https://ksuite.example.org/mcp` in your assistant: [assistants.md](assistants.md). Then the page asks for an Infomaniak token made with `user_info`, `workspace:mail` and `workspace:calendar`. A token that opens only some of these connects with those parts.

## Good to know

- Recipients are checked on the final message, just before Infomaniak is asked to send it.
- Infomaniak may e-mail everyone on an event when one person is added. So an invitation must name everyone already on the event as well as the new people.
- Attachments: at most 10 files and 3 MiB in all when writing, 10 MiB each when reading.
- Infomaniak allows 60 requests a minute. The connector keeps each connection under that.
- A connection nobody uses for 30 days can no longer be opened, and is deleted.
- What it keeps: the token and the id, name and address of the mailbox, encrypted; the person's name and address, to show who is signed in; and, for a change made with an idempotency key, the key, a hash of the arguments and the ids, yes/no answers and counts of the answer. No address, subject, title or text of a message or event.
