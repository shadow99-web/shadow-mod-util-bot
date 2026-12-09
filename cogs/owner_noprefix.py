import aiosqlite
from discord.ext import commands
from .common import embed, ok, fail
from main import DB_PATH

class OwnerNoPrefix(commands.Cog):
    def __init__(self, bot): self.bot = bot
    @commands.hybrid_command(name="noprefix", description="Manage no-prefix access.", extras={"category":"Owner","usage":"noprefix <add|remove|list|check> [user]","examples":[";noprefix list"],"permissions":"Bot owner","details":"Portal owners and granted users may execute commands without the configured prefix."})
    async def noprefix(self, ctx, action: str = 'list', user: commands.UserConverter = None):
        owners = getattr(self.bot, 'owner_ids', None) or set()
        if action in {'add','remove'} and ctx.author.id not in owners: raise commands.NotOwner()
        if action == 'add' and user:
            async with aiosqlite.connect(DB_PATH) as db: await db.execute('INSERT OR IGNORE INTO noprefix_users(user_id,added_by) VALUES(?,?)',(user.id,ctx.author.id)); await db.commit()
            self.bot.noprefix_cache.add(user.id); text=f'Granted no-prefix access to {user.mention}.'
        elif action == 'remove' and user:
            async with aiosqlite.connect(DB_PATH) as db: await db.execute('DELETE FROM noprefix_users WHERE user_id=?',(user.id,)); await db.commit()
            self.bot.noprefix_cache.discard(user.id); text=f'Revoked no-prefix access from {user.mention}.'
        elif action == 'check': text=f'Portal owner/dev: `{bool(user and user.id in owners)}`\nGranted user: `{bool(user and user.id in self.bot.noprefix_cache)}`'
        elif action == 'list': text='Portal owners/devs: ' + ', '.join(f'<@{i}>' for i in owners) + '\nGranted users: ' + ', '.join(f'<@{i}>' for i in self.bot.noprefix_cache)
        else: text='Usage: `;noprefix add|remove|list|check [@user]`'
        await ctx.send(embed=ok(text))
    @commands.hybrid_command(name="prefix", description="Set the server prefix.", extras={"category":"Owner","usage":"prefix <new prefix>","examples":[";prefix !"],"permissions":"Manage Guild","details":"Stores the prefix in SQLite for this server."})
    @commands.has_guild_permissions(manage_guild=True)
    async def prefix(self, ctx, new_prefix: str):
        if not 1 <= len(new_prefix) <= 5 or any(c.isspace() for c in new_prefix): return await ctx.send(embed=fail('Prefix must be 1-5 non-space characters.'))
        async with aiosqlite.connect(DB_PATH) as db: await db.execute('INSERT INTO guild_settings(guild_id,prefix) VALUES(?,?) ON CONFLICT(guild_id) DO UPDATE SET prefix=excluded.prefix',(ctx.guild.id,new_prefix)); await db.commit()
        await ctx.send(embed=ok(f'Prefix changed to `{new_prefix}`.'))
async def setup(bot): await bot.add_cog(OwnerNoPrefix(bot))
