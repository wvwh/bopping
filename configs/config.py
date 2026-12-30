"""
BOPPING - Configuration File
All settings, endpoints, and site lists used across modules
"""

# ──────────────────────────────────────────────
#  GENERAL
# ──────────────────────────────────────────────
VERSION = "1.0.0"
TOOL_NAME = "BOPPING"
AUTHOR = "kerch"
GITHUB = "github.com/wvwh/bopping"

TIMEOUT = 10  # seconds for HTTP requests
MAX_THREADS = 20  # parallel workers


# ──────────────────────────────────────────────
#  COLORS  (ANSI escape codes)
# ──────────────────────────────────────────────
class Color:
    RED = "\033[91m"
    DARK_RED = "\033[31m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    MAGENTA = "\033[95m"
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"


# ──────────────────────────────────────────────
#  USERNAME TRACKER  — sites to probe
# ──────────────────────────────────────────────
USERNAME_SITES: dict[str, str] = {
    "GitHub": "https://github.com/{}",
    "Twitter/X": "https://twitter.com/{}",
    "Instagram": "https://www.instagram.com/{}",
    "TikTok": "https://www.tiktok.com/@{}",
    "Reddit": "https://www.reddit.com/user/{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Twitch": "https://www.twitch.tv/{}",
    "YouTube": "https://www.youtube.com/@{}",
    "LinkedIn": "https://www.linkedin.com/in/{}",
    "Telegram": "https://t.me/{}",
    "Steam": "https://steamcommunity.com/id/{}",
    "Spotify": "https://open.spotify.com/user/{}",
    "Snapchat": "https://www.snapchat.com/add/{}",
    "Tumblr": "https://{}.tumblr.com",
    "DeviantArt": "https://www.deviantart.com/{}",
    "Flickr": "https://www.flickr.com/people/{}",
    "GitLab": "https://gitlab.com/{}",
    "Bitbucket": "https://bitbucket.org/{}",
    "Pastebin": "https://pastebin.com/u/{}",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
    "ProductHunt": "https://www.producthunt.com/@{}",
    "Replit": "https://replit.com/@{}",
    "Codecademy": "https://www.codecademy.com/profiles/{}",
    "Keybase": "https://keybase.io/{}",
    "Cashapp": "https://cash.app/${}",
    "VK": "https://vk.com/{}",
    "Behance": "https://www.behance.net/{}",
    "Dribbble": "https://dribbble.com/{}",
    "Medium": "https://medium.com/@{}",
    "Substack": "https://{}.substack.com",
    "SoundCloud": "https://soundcloud.com/{}",
    "Bandcamp": "https://{}.bandcamp.com",
    "Mixcloud": "https://www.mixcloud.com/{}/",
    "Last.fm": "https://www.last.fm/user/{}",
    "Chess.com": "https://www.chess.com/member/{}",
    "Roblox": "https://www.roblox.com/user.aspx?username={}",
    "Minecraft": "https://namemc.com/profile/{}",
    "DockerHub": "https://hub.docker.com/u/{}",
    "NPM": "https://www.npmjs.com/~{}",
    "PyPI": "https://pypi.org/user/{}/",
}

# ──────────────────────────────────────────────
#  EMAIL TRACKER  — key-free investigation
# ──────────────────────────────────────────────
# NOTE: Bopping does NOT use any paid/API-key service for email intel.
# Everything below is a free, public, keyless endpoint or local heuristic.

# Public breach-check endpoints that require NO API key.
# XposedOrNot exposes a free, keyless breach API.
EMAIL_BREACH_APIS: dict[str, str] = {
    "XposedOrNot": "https://api.xposedornot.com/v1/check-email/{}",
}

# Gravatar reveals a public profile (name, location, linked accounts) keyed
# only by the MD5 of the lowercased email — no key required.
GRAVATAR_JSON = "https://en.gravatar.com/{}.json"
GRAVATAR_AVATAR = "https://www.gravatar.com/avatar/{}?d=404&s=200"

# Disposable / temporary email providers (local heuristic, no network).
DISPOSABLE_EMAIL_DOMAINS: set[str] = {
    "mailinator.com", "guerrillamail.com", "10minutemail.com", "tempmail.com",
    "temp-mail.org", "throwawaymail.com", "yopmail.com", "getnada.com",
    "trashmail.com", "sharklasers.com", "maildrop.cc", "dispostable.com",
    "fakeinbox.com", "mailnesia.com", "mohmal.com", "emailondeck.com",
    "spamgourmet.com", "mailcatch.com", "tempinbox.com", "burnermail.io",
    "33mail.com", "anonbox.net", "mintemail.com", "mytemp.email",
    "tempmailo.com", "moakt.com", "inboxkitten.com", "harakirimail.com",
}

# Free / public webmail providers (local heuristic, no network).
FREE_EMAIL_PROVIDERS: set[str] = {
    "gmail.com", "googlemail.com", "yahoo.com", "ymail.com", "outlook.com",
    "hotmail.com", "live.com", "msn.com", "icloud.com", "me.com", "mac.com",
    "aol.com", "proton.me", "protonmail.com", "pm.me", "gmx.com", "gmx.net",
    "zoho.com", "mail.com", "yandex.com", "yandex.ru", "tutanota.com",
    "fastmail.com", "hey.com", "bol.com.br", "uol.com.br", "terra.com.br",
}

# Role-based / non-personal local parts (local heuristic, no network).
ROLE_ACCOUNT_PREFIXES: set[str] = {
    "admin", "administrator", "info", "support", "sales", "contact", "hello",
    "help", "office", "team", "billing", "noreply", "no-reply", "postmaster",
    "webmaster", "abuse", "security", "root", "marketing", "hr", "jobs",
    "careers", "service", "mail", "news", "newsletter", "feedback",
}

# Public, keyless OSINT search templates. {q} = url-encoded query.
EMAIL_DORKS: dict[str, str] = {
    "Google (exact)":   "https://www.google.com/search?q=%22{q}%22",
    "Bing":             "https://www.bing.com/search?q=%22{q}%22",
    "DuckDuckGo":       "https://duckduckgo.com/?q=%22{q}%22",
    "Pastebin dork":    "https://www.google.com/search?q=%22{q}%22+site:pastebin.com",
    "GitHub code":      "https://github.com/search?q=%22{q}%22&type=code",
    "LinkedIn":         "https://www.google.com/search?q=%22{q}%22+site:linkedin.com",
    "Public docs":      "https://www.google.com/search?q=%22{q}%22+filetype:pdf+OR+filetype:xlsx+OR+filetype:csv",
}

# Public, keyless phone OSINT search templates. {q} = url-encoded number.
PHONE_DORKS: dict[str, str] = {
    "Google (exact)":   "https://www.google.com/search?q=%22{q}%22",
    "Bing":             "https://www.bing.com/search?q=%22{q}%22",
    "DuckDuckGo":       "https://duckduckgo.com/?q=%22{q}%22",
    "Truecaller":       "https://www.truecaller.com/search/{q}",
    "WhoCallsMe":       "https://whocallsme.com/Phone-Number.aspx/{q}",
    "Social dork":      "https://www.google.com/search?q=%22{q}%22+(site:facebook.com+OR+site:instagram.com+OR+site:linkedin.com)",
}

# ──────────────────────────────────────────────
#  IP / GEO  — lookup providers
# ──────────────────────────────────────────────
IP_APIS: list[str] = [
    "http://ip-api.com/json/{}?fields=66846719",
    "https://ipinfo.io/{}/json",
    "https://ipwho.is/{}",
]

# ──────────────────────────────────────────────
#  PHONE  — key-free lookup
# ──────────────────────────────────────────────
# Phone intelligence is 100% local via the `phonenumbers` offline database
# (carrier, region, line type, timezones) — no API key, no network needed.

# ──────────────────────────────────────────────
#  NETWORK SCANNING
# ──────────────────────────────────────────────
COMMON_PORTS: list[int] = [
    21,
    22,
    23,
    25,
    53,
    80,
    110,
    119,
    123,
    143,
    161,
    194,
    443,
    445,
    500,
    993,
    995,
    1723,
    3306,
    3389,
    5900,
    8080,
    8443,
    8888,
    27017,
]

SQL_PAYLOADS: list[str] = [
    "'",
    "''",
    "`",
    "``",
    ",",
    '"',
    '""',
    "/",
    "//",
    "\\",
    "//\\//",
    "//*",
    "*/*",
    "' OR '1'='1",
    "' OR 1=1--",
    '" OR ""="',
    "1' ORDER BY 1--",
    "1' ORDER BY 2--",
    "1' ORDER BY 3--",
    "1' UNION SELECT null--",
    "1' UNION SELECT null,null--",
    "admin'--",
    "' OR 'x'='x",
    "'; DROP TABLE users--",
]

XSS_PAYLOADS: list[str] = [
    "<script>alert(1)</script>",
    "<img src=x onerror=alert(1)>",
    "javascript:alert(1)",
    "'><script>alert(1)</script>",
    "<svg onload=alert(1)>",
]

# ──────────────────────────────────────────────
#  ROBLOX  — endpoints
# ──────────────────────────────────────────────
ROBLOX_USER_API = "https://users.roblox.com/v1/users/{}"
ROBLOX_GAMES_API = "https://games.roblox.com/v1/games?universeIds={}"
ROBLOX_AVATAR_API = (
    "https://thumbnails.roblox.com/v1/users/avatar?userIds={}&size=420x420&format=Png"
)
ROBLOX_FRIENDS_API = "https://friends.roblox.com/v1/users/{}/friends/count"
ROBLOX_PLACE_API = (
    "https://games.roblox.com/v1/games/multiget-place-details?placeIds={}"
)

# ──────────────────────────────────────────────
#  DISCORD WEBHOOK
# ──────────────────────────────────────────────
DISCORD_WEBHOOK_REGEX = (
    r"https://discord(app)?\.com/api/webhooks/[0-9]+/[A-Za-z0-9\-_]+"
)

# ──────────────────────────────────────────────
#  DARK WEB  — onion link categories
# ──────────────────────────────────────────────
DARKWEB_LINKS: dict[str, list[dict]] = {
    "Search Engines": [
        {
            "name": "DuckDuckGo Onion",
            "url": "https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion",
        },
        {
            "name": "Ahmia",
            "url": "http://juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion",
        },
        {
            "name": "Torch",
            "url": "http://xmh57jrknzkhv6y3ls3ubitzfqnkrwxhopf5aygthi7d6rplyvk3noyd.onion",
        },
        {
            "name": "Haystack",
            "url": "http://haystakvxad7wbk5.onion",
        },
        {
            "name": "Not Evil",
            "url": "http://hss3uro2hsxfogfq.onion",
        },
    ],
    "Privacy Tools": [
        {
            "name": "ProtonMail Onion",
            "url": "https://protonmailrmez3lotccipshtkleegetolb73fuirgj7r4o4vfu7ozyd.onion",
        },
        {
            "name": "Tor Project",
            "url": "http://2gzyxa5ihm7nsggfxnu52rck2vv4rvmdlkiu3zzui5du4xyclen53wid.onion",
        },
    ],
    "News & Media": [
        {
            "name": "BBC Onion",
            "url": "https://www.bbcnewsd73hkzno2ini43t4gblxvycyac5aw4gnv7t2rccijh7745uqd.onion",
        },
        {
            "name": "The New York Times",
            "url": "https://www.nytimesn7cgmftshazwhfgzm37qxb44r64ytbb2dj3x62d2lljsciiyd.onion",
        },
        {
            "name": "Deutsche Welle",
            "url": "https://www.dwnewsgngmhlplxy6o2twtfgjnrnjxbegbwqx6wnotdhkzt562tszfid.onion",
        },
    ],
    "Security Research": [
        {
            "name": "SecureDrop",
            "url": "http://sdolvtfhatvsysc6l34d65ymdwxcujausv7k5jk4cy5ttzhjoi6fzvyd.onion",
        },
        {"name": "Exploit DB Mirror", "url": "http://expyuzz4wqqyqhjn.onion"},
        {
            "name": "Have I Been Pwned (referência clearnet)",
            "url": "https://haveibeenpwned.com",
        },
    ],
}

# ──────────────────────────────────────────────
#  LOGGING
# ──────────────────────────────────────────────
LOG_DIR = "logs"
DATA_DIR = "data"
LOG_FILE = "logs/bopping.log"
