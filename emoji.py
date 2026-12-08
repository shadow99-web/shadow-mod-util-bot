"""Centralized emoji registry. Replace placeholder IDs with server emoji IDs if desired."""
class Emojis:
    OK = "✅"; ERROR = "❌"; WARN = "⚠️"; INFO = "ℹ️"; LOADING = "⏳"
    ARROW = "➜"; BULLET = "•"; SHIELD = "🛡️"; HAMMER = "🔨"; TOOL = "🛠️"
    NAV = "🧭"; USER = "👤"; SERVER = "🖥️"; CLOCK = "🕒"; LOCK = "🔒"
    # Optional custom emoji placeholders; fallback Unicode above keeps embeds portable.
    CUSTOM_OK = "<:success:000000000000000000>"
    CUSTOM_ERROR = "<:error:000000000000000000>"
