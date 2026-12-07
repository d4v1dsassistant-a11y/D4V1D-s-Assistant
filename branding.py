"""Branding: the bot's name and logo, shown everywhere (dashboard, pages, the AI).

To rebrand you only need two things:
  1. BOT_NAME in your env vars. Empty = "Pixel Bot".
  2. Your logo saved as dashboard/static/logo.png (also used as the favicon).

If BOT_NAME is set, the bot also renames itself and sets its avatar on Discord from the
same name and logo (see utils/brand_sync.py).
"""
import os

DEFAULT_NAME = "Pixel Bot"
NAME = os.getenv("BOT_NAME", "").strip()                        # empty = Pixel Bot
# Rarely needed: use different files from dashboard/static/ for the logo / favicon.
LOGO_FILE = os.getenv("BOT_LOGO_FILE", "logo.png").strip() or "logo.png"
FAVICON_FILE = os.getenv("BOT_FAVICON_FILE", "logo.png").strip() or "logo.png"

# ─── Private bot (one server only) ─────────────────────────────────────────
# Set GUILD_ID (in .env / Railway variables) to the ID of YOUR server and the bot becomes
# private: it leaves every other server, ignores commands anywhere else, refuses invites to
# new servers, hides every "Add to Discord" button, and the dashboard only opens that server.
# Leave GUILD_ID empty and nothing changes (public bot).
# BOT_PRIVATE=false switches private mode off even when GUILD_ID is set.
#
# One thing code can't do: Discord's own "Add App" button on the bot's profile. Turn it off in
# the Developer Portal -> your app -> Installation (Install Link: None) and Bot (untick
# "Public Bot").
GUILD_ID_RAW = os.getenv("GUILD_ID", "").strip()
_PRIVATE_FLAG = os.getenv("BOT_PRIVATE", "").strip().lower()
# ────────────────────────────────────────────────────────────────────────────


def guild_id():
    """The one allowed server ID as an int, or None when GUILD_ID is empty/invalid."""
    return int(GUILD_ID_RAW) if GUILD_ID_RAW.isdigit() else None


def private() -> bool:
    """True when the bot is locked to the single server in GUILD_ID."""
    if _PRIVATE_FLAG in ("0", "false", "no", "off"):
        return False
    return guild_id() is not None


def guild_allowed(gid) -> bool:
    """May the bot work in this server? Always True for a public bot."""
    if not private():
        return True
    try:
        return int(gid) == guild_id()
    except (TypeError, ValueError):
        return False


def name() -> str:
    """The bot's display name (Pixel Bot when BOT_NAME is empty)."""
    return NAME or DEFAULT_NAME


def logo_url() -> str:
    """URL path for the in-page logo, e.g. /static/logo.png."""
    return f"/static/{LOGO_FILE}"


def favicon_url() -> str:
    """URL path for the favicon, e.g. /static/logo.png."""
    return f"/static/{FAVICON_FILE}"
