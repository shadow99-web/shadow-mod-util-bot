from __future__ import annotations
import asyncio, os, logging
from pathlib import Path
import aiosqlite, discord
from discord.ext import commands
from dotenv import load_dotenv
from keep_alive import keep_alive

load_dotenv()
DB_PATH = Path('data/bot.db')
DB_PATH.parent.mkdir(exist_ok=True)
log = logging.getLogger('shadow')
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s: %(message)s')

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.executescript("""
        CREATE TABLE IF NOT EXISTS guild_settings (guild_id INTEGER PRIMARY KEY, prefix TEXT NOT NULL DEFAULT ';');
        CREATE TABLE IF NOT EXISTS noprefix_users (user_id INTEGER PRIMARY KEY, added_by INTEGER NOT NULL, added_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS afk (guild_id INTEGER, user_id INTEGER, reason TEXT, since TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, PRIMARY KEY(guild_id,user_id));
        CREATE TABLE IF NOT EXISTS reminders (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, channel_id INTEGER, remind_at REAL, text TEXT);
        """); await db.commit()

async def get_prefix(bot, message):
    if not message.guild: return commands.when_mentioned_or(';')(bot, message)
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            row = await (await db.execute('SELECT prefix FROM guild_settings WHERE guild_id=?', (message.guild.id,))).fetchone()
    except aiosqlite.Error:
        log.exception('Prefix database unavailable; using default prefix')
        row = None
    prefix = row[0] if row else ';'
    base = commands.when_mentioned_or(prefix)(bot, message)
    token = message.content.split(maxsplit=1)[0].lower() if message.content else ''
    for marker in (prefix, ';'):
        if marker and token.startswith(marker):
            token = token[len(marker):]
            break
    names = {c.name.lower() for c in bot.commands} | {a.lower() for c in bot.commands for a in c.aliases}
    owners = getattr(bot, 'owner_ids', None) or set()
    if message.author.id in owners or message.author.id in bot.noprefix_cache:
        if token in names:
            mention = f'<@{bot.user.id}> ' if bot.user else ''
            return ('', prefix, mention)
    return base

class ShadowBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default(); intents.message_content = True; intents.members = True; intents.moderation = True
        super().__init__(command_prefix=get_prefix, intents=intents, help_command=None)
        self.owner_ids: set[int] = set()
        self.noprefix_cache: set[int] = set()
        self.add_check(self._permission_check)

    async def _permission_check(self, ctx):
        required = (getattr(ctx.command, 'extras', {}) or {}).get('permissions', 'None')
        if required in (None, '', 'None', 'Bot owner'):
            return True
        if ctx.guild is None:
            return True
        permission = {'Manage Guild': 'manage_guild', 'Manage Messages': 'manage_messages',
                      'Manage Channels': 'manage_channels', 'Manage Roles': 'manage_roles',
                      'Manage Nicknames': 'manage_nicknames', 'Manage Threads': 'manage_threads',
                      'Move Members': 'move_members', 'Deafen Members': 'deafen_members',
                      'Kick Members': 'kick_members', 'Ban Members': 'ban_members',
                      'Moderate Members': 'moderate_members', 'View Audit Log': 'view_audit_log',
                      'Administrator': 'administrator'}.get(required)
        if permission and not getattr(ctx.author.guild_permissions, permission, False):
            raise commands.MissingPermissions([permission])
        return True
    async def setup_hook(self):
        await init_db()
        try:
            app_info = await self.application_info()
            if app_info.team:
                self.owner_ids = {member.id for member in app_info.team.members}
            elif app_info.owner:
                self.owner_ids = {app_info.owner.id}
        except discord.DiscordException:
            log.exception('Could not detect application owner/team; owner-only features are disabled')
        async with aiosqlite.connect(DB_PATH) as db:
            rows = await (await db.execute('SELECT user_id FROM noprefix_users')).fetchall()
        self.noprefix_cache = {r[0] for r in rows}
        for extension in ('cogs.help','cogs.owner_noprefix','cogs.moderation_core','cogs.moderation_server','cogs.utility_info','cogs.utility_tools'):
            try:
                await self.load_extension(extension)
            except Exception:
                log.exception('Could not load extension %s', extension)
        permission_names = {'Manage Guild': 'manage_guild', 'Manage Messages': 'manage_messages',
                            'Manage Channels': 'manage_channels', 'Manage Roles': 'manage_roles',
                            'Manage Nicknames': 'manage_nicknames', 'Manage Threads': 'manage_threads',
                            'Move Members': 'move_members', 'Deafen Members': 'deafen_members',
                            'Kick Members': 'kick_members', 'Ban Members': 'ban_members',
                            'Moderate Members': 'moderate_members', 'View Audit Log': 'view_audit_log',
                            'Administrator': 'administrator'}
        for command in self.commands:
            app_command = getattr(command, 'app_command', None)
            permission_name = (getattr(command, 'extras', {}) or {}).get('permissions')
            permission_attr = permission_names.get(permission_name)
            if app_command and permission_attr:
                app_command.default_permissions = discord.Permissions(**{permission_attr: True})
        try:
            synced = await self.tree.sync()
            print(f'Synced {len(synced)} application commands.')
        except Exception as exc:
            log.exception('Application-command sync failed; prefix commands remain available: %s', exc)
    async def on_ready(self): print(f'Logged in as {self.user} ({self.user.id})')
    async def on_command_error(self, ctx, error):
        if hasattr(error, 'original'): error = error.original
        if isinstance(error, commands.CommandNotFound): return
        if isinstance(error, commands.MissingPermissions): text = 'You do not have the required Discord permission.'
        elif isinstance(error, commands.NotOwner): text = 'This command is restricted to the detected bot owner or Developer Portal team.'
        elif isinstance(error, commands.MissingRequiredArgument): text = f'Missing argument: `{error.param.name}`.'
        elif isinstance(error, commands.BadArgument): text = 'One of the supplied arguments is invalid.'
        elif isinstance(error, commands.BotMissingPermissions): text = 'The bot lacks the Discord permissions required for this command.'
        elif isinstance(error, commands.CommandOnCooldown): text = f'Try again in {error.retry_after:.1f} seconds.'
        elif isinstance(error, commands.NoPrivateMessage): text = 'This command can only be used in a server.'
        elif isinstance(error, commands.CheckFailure): text = 'You do not meet the requirements for this command.'
        elif isinstance(error, commands.CommandInvokeError):
            log.exception('Command %s failed', getattr(ctx.command, 'qualified_name', 'unknown'), exc_info=error.original)
            text = 'The command failed while running. Check the bot log for details.'
        else: log.exception('Unhandled command error', exc_info=error); text = 'The command could not be completed.'
        kwargs = {'embed': discord.Embed(title='❌ Error', description=text, colour=0xED4245)}
        if ctx.interaction is not None: kwargs['ephemeral'] = True
        await ctx.send(**kwargs)

bot = ShadowBot()
async def runner():
    keep_alive(); token = os.getenv('DISCORD_TOKEN')
    if not token: raise RuntimeError('DISCORD_TOKEN is not set')
    await bot.start(token)
if __name__ == '__main__': asyncio.run(runner())
