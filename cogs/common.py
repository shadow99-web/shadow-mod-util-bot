from __future__ import annotations
import discord
from discord.ext import commands

DARK = 0x2B2D31

def embed(title: str, description: str = '', *, colour: int = DARK) -> discord.Embed:
    return discord.Embed(title=title, description=description, colour=colour)

def ok(text: str) -> discord.Embed: return embed('✅ Done', text)
def fail(text: str) -> discord.Embed: return embed('❌ Error', text, colour=0xED4245)
def require_guild():
    async def predicate(ctx):
        if ctx.guild is None: raise commands.NoPrivateMessage()
        return True
    return commands.check(predicate)

def meta(category, usage, details, permissions='None', examples=None):
    return {'category': category, 'usage': usage, 'examples': examples or [f';{usage.split()[0]}'], 'permissions': permissions, 'details': details}

async def send(ctx, message=None, *, embed_obj=None, ephemeral=None):
    if embed_obj is None: embed_obj = ok(message or '')
    if ephemeral is None:
        ephemeral = ctx.interaction is not None
    await ctx.send(embed=embed_obj, ephemeral=ephemeral)
