"""
BOPPING — Email Tracker  (key-free)

Investigates an email address WITHOUT any API key:

  • Syntax validation + local part / domain breakdown
  • Classification: disposable, free webmail, role-based account
  • Domain intelligence via key-free DNS-over-HTTPS (MX / A / deliverability)
  • Gravatar profile — reveals real name, location & LINKED ACCOUNTS when set
  • Breach exposure via the free, keyless XposedOrNot public API
  • Ready-to-use OSINT search dorks across public sources
  • Saves a clean JSON + human-readable TXT report

No Have I Been Pwned key, no Hunter.io key, nothing to configure.
"""

import re
import hashlib
from urllib.parse import quote

from configs.config import (
    EMAIL_BREACH_APIS, GRAVATAR_JSON, GRAVATAR_AVATAR,
    DISPOSABLE_EMAIL_DOMAINS, FREE_EMAIL_PROVIDERS,
    ROLE_ACCOUNT_PREFIXES, EMAIL_DORKS,
)
from core import ui, http_client, logger, dns_utils


_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _validate_format(email: str) -> bool:
    return bool(_EMAIL_RE.match(email))


def _classify(local: str, domain: str) -> dict:
    """Pure-local classification — no network calls."""
    return {
        "disposable":  domain in DISPOSABLE_EMAIL_DOMAINS,
        "free_webmail": domain in FREE_EMAIL_PROVIDERS,
        "role_account": local.split("+")[0].lower() in ROLE_ACCOUNT_PREFIXES,
        "has_plus_tag": "+" in local,
    }


def _domain_intel(domain: str) -> dict:
    """Key-free domain checks: MX (deliverability) + A record, via DoH."""
    mx = dns_utils.mx_hosts(domain)
    a = dns_utils.a_record(domain)
    return {
        "mx_records": mx,
        "a_record": a or "N/A",
        "deliverable": bool(mx),      # domain can receive mail if it has MX
        "resolvable": bool(a),
    }


def _gravatar(email: str) -> dict | None:
    """
    Key-free Gravatar lookup. The public profile can expose the person's
    display name, location, bio and LINKED social accounts.
    """
    digest = hashlib.md5(email.strip().lower().encode()).hexdigest()
    result: dict = {"hash": digest, "avatar_url": GRAVATAR_AVATAR.format(digest)}

    # Does an avatar exist at all? (d=404 → 404 when none)
    avatar = http_client.get(GRAVATAR_AVATAR.format(digest))
    result["has_avatar"] = bool(avatar and avatar.status_code == 200)

    r = http_client.get(GRAVATAR_JSON.format(digest))
    if not r or r.status_code != 200:
        return result if result["has_avatar"] else None
    try:
        entry = r.json().get("entry", [{}])[0]
    except (ValueError, IndexError, AttributeError):
        return result if result["has_avatar"] else None

    result["profile_url"] = entry.get("profileUrl")
    result["display_name"] = entry.get("displayName")
    names = entry.get("name") or {}
    if isinstance(names, dict):
        result["full_name"] = names.get("formatted")
    result["location"] = entry.get("currentLocation")
    about = entry.get("aboutMe")
    if about:
        result["about"] = about
    accounts = entry.get("accounts") or []
    result["linked_accounts"] = [
        {"service": a.get("shortname") or a.get("name"), "url": a.get("url")}
        for a in accounts if isinstance(a, dict)
    ]
    verified = entry.get("urls") or []
    result["linked_urls"] = [u.get("value") for u in verified if isinstance(u, dict)]
    return result


def _breaches(email: str) -> dict:
    """Key-free breach exposure via XposedOrNot public API."""
    out: dict = {"source": "XposedOrNot", "checked": False, "breaches": []}
    url = EMAIL_BREACH_APIS["XposedOrNot"].format(quote(email))
    r = http_client.get(url)
    if not r:
        return out
    out["checked"] = True
    if r.status_code == 404:
        return out  # not found in any breach
    if r.status_code != 200:
        out["checked"] = False
        return out
    try:
        data = r.json()
    except ValueError:
        return out
    # XposedOrNot returns {"breaches": [["Site1","Site2",...]]} or {"Error": "Not found"}
    found = data.get("breaches")
    if isinstance(found, list) and found:
        flat = found[0] if found and isinstance(found[0], list) else found
        out["breaches"] = [b for b in flat if b]
    return out


def _dorks(email: str) -> dict:
    q = quote(email)
    return {name: tpl.format(q=q) for name, tpl in EMAIL_DORKS.items()}


def run() -> None:
    ui.section_title("Email Tracker")
    email = ui.ask("Enter email address to investigate")
    if not email:
        ui.print_error("No email provided.")
        ui.pause()
        return

    email = email.strip()
    if not _validate_format(email):
        ui.print_error("Invalid email format.")
        ui.pause()
        return

    local, domain = email.rsplit("@", 1)
    domain = domain.lower()
    results: dict = {"email": email, "local_part": local, "domain": domain}

    # ── 1. Local classification ───────────────────────────────
    ui.section_title("Classification")
    cls = _classify(local, domain)
    results["classification"] = cls
    ui.print_result("Disposable",    "Yes" if cls["disposable"] else "No",
                    found=not cls["disposable"])
    ui.print_result("Free webmail",  "Yes" if cls["free_webmail"] else "No")
    ui.print_result("Role account",  "Yes" if cls["role_account"] else "No")
    ui.print_result("Plus-tag used", "Yes" if cls["has_plus_tag"] else "No")

    # ── 2. Domain / deliverability (key-free DoH) ─────────────
    ui.section_title("Domain Intelligence")
    ui.print_info("Resolving DNS via key-free DNS-over-HTTPS ...")
    dom = _domain_intel(domain)
    results["domain_intel"] = dom
    ui.print_result("Resolvable",    "Yes" if dom["resolvable"] else "No",
                    found=dom["resolvable"])
    ui.print_result("A record",      dom["a_record"])
    ui.print_result("Accepts mail",  "Yes (MX present)" if dom["deliverable"] else "No MX found",
                    found=dom["deliverable"])
    for i, host in enumerate(dom["mx_records"][:5], 1):
        ui.print_result(f"  MX #{i}", host)

    # ── 3. Gravatar (key-free, exposes linked accounts) ──────
    ui.section_title("Gravatar Profile")
    ui.print_info("Checking Gravatar (key-free) ...")
    grav = _gravatar(email)
    if grav:
        results["gravatar"] = grav
        ui.print_result("Has avatar",   "Yes" if grav.get("has_avatar") else "No",
                        found=bool(grav.get("has_avatar")))
        ui.print_result("Avatar URL",   grav.get("avatar_url", "?"))
        if grav.get("display_name"):
            ui.print_result("Display name", grav["display_name"])
        if grav.get("full_name"):
            ui.print_result("Full name",   grav["full_name"])
        if grav.get("location"):
            ui.print_result("Location",    grav["location"])
        if grav.get("profile_url"):
            ui.print_result("Profile URL", grav["profile_url"])
        linked = grav.get("linked_accounts") or []
        if linked:
            ui.print_info(f"Linked accounts found: {len(linked)}")
            for acc in linked:
                ui.print_found(acc.get("service", "account") or "account",
                               acc.get("url", "?"))
        for u in grav.get("linked_urls") or []:
            ui.print_found("verified url", u)
    else:
        results["gravatar"] = None
        ui.print_not_found("No public Gravatar profile for this email")

    # ── 4. Breach exposure (key-free) ────────────────────────
    ui.section_title("Breach Exposure")
    ui.print_info("Querying public breach database (XposedOrNot, key-free) ...")
    br = _breaches(email)
    results["breach_check"] = br
    if not br["checked"]:
        ui.print_error("Breach source unreachable (network issue or rate limit).")
    elif not br["breaches"]:
        ui.print_success("No known breaches for this email.")
    else:
        ui.print_error(f"Exposed in {len(br['breaches'])} known breach(es):")
        for name in br["breaches"]:
            ui.print_result(f"  {name}", "breach", found=False)

    # ── 5. OSINT dorks ───────────────────────────────────────
    ui.section_title("OSINT Pivot Links")
    dorks = _dorks(email)
    results["osint_links"] = dorks
    for name, url in dorks.items():
        ui.print_found(name, url)
    ui.print_info("Open these in a browser to pivot across public sources.")

    # ── 6. Report ────────────────────────────────────────────
    summary = [
        f"Email:        {email}",
        f"Domain:       {domain} ({'deliverable' if dom['deliverable'] else 'no MX'})",
        f"Disposable:   {'YES' if cls['disposable'] else 'no'}",
        f"Gravatar:     {'yes' if (grav and grav.get('has_avatar')) else 'no'}",
        f"Breaches:     {len(br['breaches']) if br['checked'] else 'unknown'}",
    ]
    save = ui.ask("\nSave full report? [y/N]").lower()
    if save == "y":
        paths = logger.save_report("email_tracker", "Email Investigation",
                                   results, summary)
        ui.print_success(f"Report → {paths['report']}")
        ui.print_success(f"JSON   → {paths['json']}")

    logger.log("EMAIL_TRACKER",
               f"email={email} breaches={len(br['breaches']) if br['checked'] else '?'}")
    ui.pause()
