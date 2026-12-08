# Shadow Mod Util Bot

A moderation and utility Discord bot built on `discord.py 2.x`. It provides 110 commands. Discord allows 100 global application commands, so the first 100 are hybrid slash/prefix commands and the final 10 are prefix-only; all commands retain help metadata and work with the configurable `;` prefix.

## Setup

1. Copy `.env.example` to `.env` and set `DISCORD_TOKEN`.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Invite the bot with the `bot` and `applications.commands` scopes and the permissions required by the commands you plan to use.
4. Run `python main.py`.

The bot discovers the application owner or Developer Portal team in `setup_hook`; no owner ID is stored in environment variables. SQLite data is created in `data/bot.db`.

## Hosting

The included `Dockerfile` exposes the health server on port `7860`. Keep the bot token in the host secret manager, never in Git.
