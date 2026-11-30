"""The sign-in pages a person sees: the token, and (only for an assistant we do
not know) one "Allow?".

Plain HTML, no script. The look is the operator's: with a brand folder
(settings ``[brand]``) the pages use its stylesheets and logo in a header band;
without one, a small neutral style. Every page names the assistant that is
asking and links to the source code at its foot (AGPL-3.0 section 13).
"""

from __future__ import annotations

import html
from dataclasses import dataclass

LANGS = ("en", "fr", "de")

T: dict[str, dict[str, str]] = {
    "title.connect": {"en": "Connect {app} to {assistant}", "fr": "Connecter {app} à {assistant}", "de": "{app} mit {assistant} verbinden"},
    "lead": {"en": "{assistant} will use {app} as you, with your own rights — nothing more.",
             "fr": "{assistant} utilisera {app} en votre nom, avec vos propres droits — rien de plus.",
             "de": "{assistant} nutzt {app} als Sie, mit Ihren eigenen Rechten — nicht mehr."},
    "wants.unverified": {
        "en": "“{name}” ({host}) wants to use your {app}. It is not an assistant we know: continue only if you added it yourself.",
        "fr": "« {name} » ({host}) veut utiliser votre {app}. Ce n’est pas un assistant que nous connaissons : continuez seulement si vous l’avez ajouté vous-même.",
        "de": "„{name}“ ({host}) möchte Ihr {app} verwenden. Diesen Assistenten kennen wir nicht: Fahren Sie nur fort, wenn Sie ihn selbst hinzugefügt haben."},
    "next": {"en": "Next:", "fr": "Ensuite :", "de": "Als Nächstes:"},
    "connect": {"en": "Connect", "fr": "Connecter", "de": "Verbinden"},
    "not.now": {"en": "Not now", "fr": "Pas maintenant", "de": "Nicht jetzt"},
    "try.again": {"en": "Try again", "fr": "Réessayer", "de": "Erneut versuchen"},
    "back.to": {"en": "Back to {assistant}", "fr": "Retour à {assistant}", "de": "Zurück zu {assistant}"},
    "ok.title": {"en": "{app} is connected to {assistant}.", "fr": "{app} est connecté à {assistant}.", "de": "{app} ist mit {assistant} verbunden."},
    "ok.who": {"en": "Signed in as {who}", "fr": "Connecté en tant que {who}", "de": "Angemeldet als {who}"},
    "ok.back": {"en": "You can go back to {assistant} now.", "fr": "Vous pouvez revenir à {assistant}.", "de": "Sie können jetzt zu {assistant} zurückkehren."},
    "fail.title": {"en": "{app} didn't connect. Nothing was changed.", "fr": "{app} n’a pas été connecté. Rien n’a été modifié.",
                   "de": "{app} wurde nicht verbunden. Nichts wurde geändert."},
    "allow.title": {"en": "Allow “{name}”?", "fr": "Autoriser « {name} » ?", "de": "„{name}“ erlauben?"},
    "allow.line": {"en": "It will read and change what you can in {app}, as {who}.",
                   "fr": "Il pourra lire et modifier ce que vous pouvez dans {app}, en tant que {who}.",
                   "de": "Er kann in {app} lesen und ändern, was Sie können, als {who}."},
    "allow": {"en": "Allow", "fr": "Autoriser", "de": "Erlauben"},
    "connector": {"en": "{app} connector", "fr": "Connecteur {app}", "de": "{app}-Connector"},
    # The person pastes an API token made in Infomaniak's Manager.
    # "Create a token" / "Créer un token" / "Token erstellen" and "API token" are Infomaniak's own words
    # (its help pages in each language); the scope names are Infomaniak's identifiers. "token" is masculine
    # in French (le token) and neuter in German (das Token).
    "step.open.ksuite": {"en": "Open Infomaniak", "fr": "Ouvrir Infomaniak", "de": "Infomaniak öffnen"},
    "step.add.ksuite": {"en": "Create a token with user_info, workspace:mail and workspace:calendar",
                        "fr": "Créer un token avec user_info, workspace:mail et workspace:calendar",
                        "de": "Token mit user_info, workspace:mail und workspace:calendar erstellen"},
    "step.paste.ksuite": {"en": "Paste it below", "fr": "Collez-le ci-dessous", "de": "Unten einfügen"},
    "token.label": {"en": "API token", "fr": "Token API", "de": "API-Token"},
    "token.placeholder": {"en": "Paste your token here", "fr": "Collez votre token ici", "de": "Token hier einfügen"},
    "ok.wrong.ksuite": {"en": "Not the right account? Delete the token in Infomaniak, then connect again.",
                        "fr": "Pas le bon compte ? Supprimez le token dans Infomaniak, puis connectez-vous à nouveau.",
                        "de": "Falsches Konto? Löschen Sie das Token bei Infomaniak und verbinden Sie sich erneut."},
}

LANG_NAMES = {"en": "English", "fr": "Français", "de": "Deutsch"}

ERRORS: dict[str, dict[str, str]] = {
    "not_public": {"en": "This address cannot be reached from the internet.", "fr": "Cette adresse n’est pas joignable depuis internet.", "de": "Diese Adresse ist aus dem Internet nicht erreichbar."},
    "not_found": {"en": "No server answers at this address.", "fr": "Aucun serveur ne répond à cette adresse.", "de": "Unter dieser Adresse antwortet kein Server."},
    "unreachable": {"en": "The server at this address did not answer.", "fr": "Le serveur à cette adresse n’a pas répondu.", "de": "Der Server unter dieser Adresse hat nicht geantwortet."},
    "timeout": {"en": "The server took too long to answer. Try again.", "fr": "Le serveur a mis trop de temps à répondre. Réessayez.", "de": "Der Server hat zu lange gebraucht. Versuchen Sie es erneut."},
    "too_large": {"en": "The server sent an unexpected answer.", "fr": "Le serveur a envoyé une réponse inattendue.", "de": "Der Server hat eine unerwartete Antwort gesendet."},
    "too_many": {"en": "Too many tries. Wait a few minutes and start again from your assistant.", "fr": "Trop d’essais. Attendez quelques minutes et recommencez depuis votre assistant.", "de": "Zu viele Versuche. Warten Sie einige Minuten und beginnen Sie erneut in Ihrem Assistenten."},
    "expired": {"en": "This page has expired. Start again from your assistant.", "fr": "Cette page a expiré. Recommencez depuis votre assistant.", "de": "Diese Seite ist abgelaufen. Beginnen Sie erneut in Ihrem Assistenten."},
    "busy": {"en": "This service is busy. Try again in a few minutes.", "fr": "Ce service est occupé. Réessayez dans quelques minutes.", "de": "Dieser Dienst ist ausgelastet. Versuchen Sie es in einigen Minuten erneut."},
    "bad_request": {"en": "This sign-in link is not valid. Start again from your assistant.", "fr": "Ce lien de connexion n’est pas valide. Recommencez depuis votre assistant.", "de": "Dieser Anmeldelink ist ungültig. Beginnen Sie erneut in Ihrem Assistenten."},
    "not_allowed": {"en": "This assistant is not on the approved list.", "fr": "Cet assistant n’est pas sur la liste approuvée.", "de": "Dieser Assistent steht nicht auf der freigegebenen Liste."},
    "bad_token": {"en": "Paste the whole token, without spaces.", "fr": "Collez le token entier, sans espaces.",
                  "de": "Fügen Sie das ganze Token ohne Leerzeichen ein."},
    "token_refused": {"en": "Infomaniak refused this token. Make a new one and paste it again.",
                      "fr": "Infomaniak a refusé ce token. Créez-en un nouveau et collez-le à nouveau.",
                      "de": "Infomaniak hat dieses Token abgelehnt. Erstellen Sie ein neues und fügen Sie es erneut ein."},
    "missing_scope": {"en": "This token cannot open {part}. Make a new token with {scope} and paste it again.",
                      "fr": "Ce token ne peut pas ouvrir {part}. Créez un nouveau token avec {scope} et collez-le à nouveau.",
                      "de": "Dieses Token kann {part} nicht öffnen. Erstellen Sie ein neues Token mit {scope} und fügen Sie es erneut ein."},
    "no_mailbox": {"en": "This Infomaniak account has no mailbox this token can open.",
                   "fr": "Ce compte Infomaniak n’a aucune boîte mail que ce token puisse ouvrir.",
                   "de": "Dieses Infomaniak-Konto hat kein Postfach, das dieses Token öffnen kann."},
    "which_mailbox": {"en": "This token opens several mailboxes and none is this account’s own. Make the token while signed in as the mailbox’s owner.",
                      "fr": "Ce token ouvre plusieurs boîtes mail et aucune n’est celle de ce compte. Créez le token en étant connecté avec le compte de la boîte.",
                      "de": "Dieses Token öffnet mehrere Postfächer, aber keines gehört diesem Konto. Erstellen Sie das Token, angemeldet als Inhaber des Postfachs."},
    "account_not_listed": {"en": "This service works only with the mail domains its operator lists. Ask them to add yours.",
                           "fr": "Ce service ne fonctionne qu’avec les domaines de messagerie listés par son exploitant. Demandez-lui d’ajouter le vôtre.",
                           "de": "Dieser Dienst funktioniert nur mit den Mail-Domains, die sein Betreiber auflistet. Bitten Sie ihn, Ihre hinzuzufügen."},
    "ksuite_unreachable": {"en": "Infomaniak did not answer. Try again in a minute.", "fr": "Infomaniak n’a pas répondu. Réessayez dans une minute.",
                           "de": "Infomaniak hat nicht geantwortet. Versuchen Sie es in einer Minute erneut."},
    "ksuite_error": {"en": "Infomaniak answered with an error. Try again in a minute.", "fr": "Infomaniak a répondu par une erreur. Réessayez dans une minute.",
                     "de": "Infomaniak hat mit einem Fehler geantwortet. Versuchen Sie es in einer Minute erneut."},
    "ksuite_busy": {"en": "Infomaniak received too many requests. Wait a minute and try again.",
                    "fr": "Infomaniak a reçu trop de demandes. Attendez une minute et réessayez.",
                    "de": "Infomaniak hat zu viele Anfragen erhalten. Warten Sie eine Minute und versuchen Sie es erneut."},
}

# The parts a token can lack, in the words people read, and the scope that opens each one.
KSUITE_PARTS: dict[str, tuple[dict[str, str], str]] = {
    "profile": ({"en": "your profile", "fr": "votre profil", "de": "Ihr Profil"}, "user_info"),
    "mail": ({"en": "Mail", "fr": "Mail", "de": "Mail"}, "workspace:mail"),
    "calendar": ({"en": "Calendar", "fr": "Calendrier", "de": "Kalender"}, "workspace:calendar"),
}
_AND = {"en": "and", "fr": "et", "de": "und"}


def _joined(items: list[str], lang: str) -> str:
    if len(items) < 2:
        return "".join(items)
    return f"{', '.join(items[:-1])} {_AND.get(lang, 'and')} {items[-1]}"


def _missing_scope_words(detail: str, lang: str) -> dict[str, str]:
    """``detail`` names the missing parts (e.g. ``mail,calendar``); unknown names are dropped, never shown."""
    names = [n for n in KSUITE_PARTS if n in detail.split(",")] or list(KSUITE_PARTS)
    return {"part": _joined([KSUITE_PARTS[n][0].get(lang) or KSUITE_PARTS[n][0]["en"] for n in names], lang),
            "scope": _joined([KSUITE_PARTS[n][1] for n in names], lang)}


# An error whose words take more than {app}: the code's filler builds them from the detail.
ERROR_FILLERS = {"missing_scope": _missing_scope_words}

APP_NAMES = {"ksuite": "kSuite"}

# The accent (DESIGN.md): (accent, circle, letter on circle, light-mode line/focus, focus halo)
ACCENT = ("#E0B84A", "#C99A2E", "#101116", "#9C7A1E", "#E0B84A")

# The connect window (DESIGN.md). Dark is the approved default; light follows the system setting.
CSS = """
:root{--page:#101116;--card:#181B20;--inset:#1F242B;--text:#ECEDEF;--muted:#9BA0A8;--foot:#8F959E;--line:#2A2F36;
--blue:#5B97F5;--btn-text:#101116;--link:#5B97F5;--green:#6FD38A;--orange:#F0A24A}
@media (prefers-color-scheme:light){:root{--page:#F2F3F5;--card:#FFFFFF;--inset:#F2F4F7;--text:#15181D;--muted:#5B616B;
--foot:#6B717B;--line:#DDE1E6;--link:#2F6FD6;--green:#1E7B45;--orange:#A85A10;--accent:var(--accent-light)}}
*{box-sizing:border-box}html{color-scheme:dark light}
body{margin:0;background:var(--page);color:var(--text);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Inter,Roboto,sans-serif}
.wrap{max-width:26rem;margin:8vh auto 2rem;padding:0 1rem}
.card{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--accent);border-radius:14px;padding:1.5rem 1.6rem 1.15rem}
.head{display:flex;align-items:center;gap:.65rem;color:var(--muted);font-size:.95rem}
.circle{flex:none;width:2rem;height:2rem;border-radius:50%;background:var(--circle);color:var(--circle-ink);display:grid;place-items:center;font-weight:700;font-size:.95rem}
h1{font-size:1.3rem;line-height:1.3;font-weight:700;margin:1rem 0 .45rem}h1.ok{color:var(--green)}h1.fail{color:var(--orange)}
p{margin:.35rem 0}.lead{color:var(--muted)}.small{color:var(--muted);font-size:.875rem;margin-top:.8rem}
.connecting{display:flex;justify-content:space-between;align-items:baseline;gap:1rem;margin:.6rem 0 .2rem;color:var(--muted)}
.connecting b{color:var(--text)}.connecting button,.linkbtn{all:unset;color:var(--link);cursor:pointer}
.next{background:var(--inset);border-radius:10px;padding:.85rem 1rem;margin:.9rem 0 .4rem}.next b{display:block;margin-bottom:.15rem}
.next ol{margin:0;padding-left:1.2rem}.next li{margin:.2rem 0}a{color:var(--link);text-decoration:none}
label{display:block;margin:1rem 0 .4rem;color:var(--text)}
input{width:100%;font:inherit;padding:.7rem .8rem;border:1px solid var(--line);border-radius:8px;background:var(--inset);color:var(--text)}
input::placeholder{color:var(--muted)}input:focus{outline:none;border:2px solid var(--accent);padding:calc(.7rem - 1px) calc(.8rem - 1px);box-shadow:0 0 0 3px color-mix(in srgb,var(--halo) 40%,transparent)}
.field-err{color:var(--orange);font-weight:400;margin:.45rem 0 0}
input[aria-invalid="true"],input[aria-invalid="true"]:focus{border:2px solid var(--orange);padding:calc(.7rem - 1px) calc(.8rem - 1px)}
.primary{display:block;width:100%;min-height:44px;margin-top:1.05rem;background:var(--blue);color:var(--btn-text);border:0;border-radius:8px;font:inherit;font-weight:600;cursor:pointer;text-align:center;padding:.7rem}
.notnow{display:block;width:100%;min-height:40px;margin-top:.35rem;background:none;border:0;color:var(--muted);font:inherit;cursor:pointer}
.langs{display:flex;justify-content:center;gap:1.4rem;margin-top:1rem;font-size:.9rem}.langs a{color:var(--muted)}.langs a.on{color:var(--text);font-weight:600}
.foot{text-align:center;color:var(--foot);font-size:.78rem;margin-top:.55rem}.foot a{color:var(--foot)}
@media(max-width:480px){.wrap{margin:1rem auto;padding:0 1rem}.card{padding:1.25rem 1.1rem 1rem}}
"""


def pick_language(accept_language: str | None) -> str:
    for part in (accept_language or "").split(","):
        code = part.split(";")[0].strip().lower()[:2]
        if code in LANGS:
            return code
    return "en"


def t(key: str, lang: str, **kw: str) -> str:
    text = T[key].get(lang) or T[key]["en"]
    return text.format(**{k: v for k, v in kw.items()})


def error_text(code: str, lang: str, app: str, detail: str = "") -> str:
    entry = ERRORS.get(code) or ERRORS["bad_request"]
    filler = ERROR_FILLERS.get(code) if code in ERRORS else None
    extra = filler(detail, lang) if filler else {}
    return (entry.get(lang) or entry["en"]).format(app=APP_NAMES.get(app, app), **extra)


def e(value: object) -> str:
    return html.escape(str(value), quote=True)


@dataclass
class Asking:
    verified_name: str | None
    claimed_name: str
    return_host: str
    document_host: str = ""

    @property
    def name(self) -> str:
        return self.verified_name or self.claimed_name or "?"


# Set once at start from the settings: the publisher's label and optional extra stylesheets.
MAKER: dict[str, str] = {"label": "open source"}
BRAND: dict = {"styles": (), "logo": "", "name": ""}


def _shell(*, lang: str, app: str, asking: Asking | None, title: str, inner: str, source_url: str,
           flow_id: str | None = None, refresh_to: str | None = None) -> str:
    """The connect window: card with the app's accent line, the assistant · app head, the step, languages, foot."""
    app_name = APP_NAMES.get(app, app)
    accent, circle, ink, light, halo = ACCENT
    # The light-mode line/focus colour must come after the app's accent, or the accent wins.
    vars_ = (f":root{{--accent:{accent};--circle:{circle};--circle-ink:{ink};--accent-light:{light};--halo:{halo}}}"
             "@media (prefers-color-scheme:light){:root{--accent:var(--accent-light)}}")
    extra = "".join(f'<link rel="stylesheet" href="/brand/{e(n)}">' for n in BRAND["styles"])
    head = ""
    if asking is not None:
        letter = (asking.name.strip()[:1] or "?").upper()
        head = (f'<div class="head"><span class="circle" aria-hidden="true">{e(letter)}</span>'
                f'<span>{e(asking.name)} · {e(app_name)}</span></div>')
    langs = ""
    if flow_id:
        langs = '<nav class="langs" aria-label="Language">' + "".join(
            f'<a href="/connect/{e(flow_id)}?lang={code}"{" class=\"on\" aria-current=\"true\"" if code == lang else ""}>{e(name)}</a>'
            for code, name in LANG_NAMES.items()) + "</nav>"
    foot = (f'<p class="foot">{e(t("connector", lang, app=app_name))} · '
            f'<a href="{e(source_url)}" rel="noopener">{e(MAKER["label"])}</a></p>')
    refresh = f'<meta http-equiv="refresh" content="3;url={e(refresh_to)}">' if refresh_to else ""
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer">'
            f'{refresh}<title>{e(title)}</title><style>{CSS}{vars_}</style>{extra}</head><body>'
            f'<main class="wrap"><section class="card">{head}{inner}{langs}{foot}</section></main></body></html>')


def _hidden(csrf: str) -> str:
    return f'<input type="hidden" name="csrf" value="{e(csrf)}">'


def _not_now(flow_id: str, csrf: str, lang: str) -> str:
    return (f'<form method="post" action="/connect/{e(flow_id)}/cancel">{_hidden(csrf)}'
            f'<button class="notnow" type="submit">{e(t("not.now", lang))}</button></form>')


def _lead(asking: Asking, lang: str, app_name: str) -> str:
    if asking.verified_name:
        assistant = asking.verified_name
        if asking.document_host:
            assistant = f"{asking.verified_name} ({asking.document_host})"
        return f'<p class="lead">{e(t("lead", lang, assistant=assistant, app=app_name))}</p>'
    return f'<p class="lead">{e(t("wants.unverified", lang, name=asking.claimed_name, host=asking.return_host, app=app_name))}</p>'


def _next_box(lang: str, open_href: str, steps: list[str], opener: str) -> str:
    """The grey Next: box: 1. Open Infomaniak ↗ (new tab), then the other steps."""
    return (f'<div class="next"><b>{e(t("next", lang))}</b><ol>'
            f'<li><a href="{e(open_href)}" target="_blank" rel="noopener noreferrer">{e(opener)} ↗</a></li>'
            + "".join(f"<li>{e(step)}</li>" for step in steps) + "</ol></div>")


def token_page(*, lang: str, app: str, flow_id: str, csrf: str, asking: Asking, source_url: str, open_url: str,
               error: str = "") -> str:
    """Step 1 · Token: open Infomaniak's token page, make a token, paste it."""
    app_name = APP_NAMES.get(app, app)
    title = t("title.connect", lang, app=app_name, assistant=asking.name)
    inner = (f"<h1>{e(title)}</h1>{_lead(asking, lang, app_name)}"
             + _next_box(lang, open_url, [t("step.add." + app, lang), t("step.paste." + app, lang)],
                         opener=t("step.open." + app, lang))
             + f'<form method="post" action="/connect/{e(flow_id)}/key">{_hidden(csrf)}'
             f'<label for="key">{e(t("token.label", lang))}</label>'
             f'<input id="key" name="key" type="password" autocomplete="off" autocapitalize="none" spellcheck="false" required '
             f'maxlength="512" placeholder="{e(t("token.placeholder", lang))}">'
             + (f'<p class="field-err" role="alert">{e(error)}</p>' if error else "")
             + f'<button class="primary" type="submit">{e(t("connect", lang))}</button></form>'
             + _not_now(flow_id, csrf, lang))
    return _shell(lang=lang, app=app, asking=asking, title=title, inner=inner, source_url=source_url, flow_id=flow_id)


def connected_page(*, lang: str, app: str, asking: Asking, source_url: str, who: str, back_url: str) -> str:
    """Step 2 · Connected (green). Returns to the assistant by itself after a moment."""
    app_name = APP_NAMES.get(app, app)
    title = t("ok.title", lang, app=app_name, assistant=asking.name)
    inner = (f'<h1 class="ok">{e(title)}</h1>'
             + (f'<p>{e(t("ok.who", lang, who=who))}</p>' if who else "")
             + f'<p>{e(t("ok.back", lang, assistant=asking.name))}</p>'
             f'<p class="small">{e(t("ok.wrong." + app, lang))}</p>'
             f'<a class="primary" href="{e(back_url)}">{e(t("back.to", lang, assistant=asking.name))}</a>')
    return _shell(lang=lang, app=app, asking=asking, title=title, inner=inner, source_url=source_url, refresh_to=back_url)


def failed_page(*, lang: str, app: str, flow_id: str | None, csrf: str, asking: Asking | None, source_url: str,
                reason: str, retry_url: str | None) -> str:
    """Step 3 · Didn't connect (orange). Nothing was changed."""
    app_name = APP_NAMES.get(app, app)
    title = t("fail.title", lang, app=app_name)
    inner = (f'<h1 class="fail">{e(title)}</h1><p class="lead">{e(reason)}</p>'
             + (f'<a class="primary" href="{e(retry_url)}">{e(t("try.again", lang))}</a>' if retry_url else "")
             + (_not_now(flow_id, csrf, lang) if flow_id else ""))
    return _shell(lang=lang, app=app, asking=asking, title=title, inner=inner, source_url=source_url, flow_id=flow_id)


def allow_page(*, lang: str, app: str, flow_id: str, csrf: str, asking: Asking, source_url: str, host: str, who: str) -> str:
    """Only for an assistant we cannot verify: one explicit yes."""
    app_name = APP_NAMES.get(app, app)
    title = t("allow.title", lang, name=asking.claimed_name)
    inner = (f"<h1>{e(title)}</h1>{_lead(asking, lang, app_name)}"
             f'<p class="lead">{e(t("allow.line", lang, app=app_name, who=who))}</p>'
             f'<form method="post" action="/connect/{e(flow_id)}/allow">{_hidden(csrf)}'
             f'<button class="primary" type="submit">{e(t("allow", lang))}</button></form>'
             + _not_now(flow_id, csrf, lang))
    return _shell(lang=lang, app=app, asking=asking, title=title, inner=inner, source_url=source_url, flow_id=flow_id)


def error_page(*, lang: str, app: str, message: str, source_url: str) -> str:
    """A link that cannot be used any more (expired, invalid): the orange step, no retry."""
    return failed_page(lang=lang, app=app, flow_id=None, csrf="", asking=None, source_url=source_url,
                       reason=message, retry_url=None)
