from __future__ import annotations
import discord
from discord.ext import commands
from .common import embed, ok, fail, require_guild
from .actions import run_action

class UtilityInfo(commands.Cog):
    def __init__(self, bot): self.bot = bot

    @commands.hybrid_command(name="serverinfo", description="Show server information.", extras={"category": "Utility information", "usage": "serverinfo", "examples": [";serverinfo"], "permissions": "None", "details": "Show server information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def serverinfo(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "serverinfo", target, text)

    @commands.hybrid_command(name="userinfo", description="Show user information.", extras={"category": "Utility information", "usage": "userinfo", "examples": [";userinfo"], "permissions": "None", "details": "Show user information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def userinfo(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "userinfo", target, text)

    @commands.hybrid_command(name="avatar", description="Show a user avatar.", extras={"category": "Utility information", "usage": "avatar", "examples": [";avatar"], "permissions": "None", "details": "Show a user avatar.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def avatar(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "avatar", target, text)

    @commands.hybrid_command(name="banner", description="Show a user banner.", extras={"category": "Utility information", "usage": "banner", "examples": [";banner"], "permissions": "None", "details": "Show a user banner.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def banner(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "banner", target, text)

    @commands.hybrid_command(name="roleinfo", description="Show role information.", extras={"category": "Utility information", "usage": "roleinfo", "examples": [";roleinfo"], "permissions": "None", "details": "Show role information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def roleinfo(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "roleinfo", target, text)

    @commands.hybrid_command(name="channelinfo", description="Show channel information.", extras={"category": "Utility information", "usage": "channelinfo", "examples": [";channelinfo"], "permissions": "None", "details": "Show channel information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def channelinfo(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "channelinfo", target, text)

    @commands.hybrid_command(name="membercount", description="Show member counts.", extras={"category": "Utility information", "usage": "membercount", "examples": [";membercount"], "permissions": "None", "details": "Show member counts.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def membercount(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "membercount", target, text)

    @commands.hybrid_command(name="boosts", description="Show server boost information.", extras={"category": "Utility information", "usage": "boosts", "examples": [";boosts"], "permissions": "None", "details": "Show server boost information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def boosts(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "boosts", target, text)

    @commands.hybrid_command(name="emojis", description="List server emojis.", extras={"category": "Utility information", "usage": "emojis", "examples": [";emojis"], "permissions": "None", "details": "List server emojis.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def emojis(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "emojis", target, text)

    @commands.hybrid_command(name="stickers", description="List server stickers.", extras={"category": "Utility information", "usage": "stickers", "examples": [";stickers"], "permissions": "None", "details": "List server stickers.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def stickers(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "stickers", target, text)

    @commands.hybrid_command(name="permissions", description="Inspect member permissions.", extras={"category": "Utility information", "usage": "permissions", "examples": [";permissions"], "permissions": "None", "details": "Inspect member permissions.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def permissions(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "permissions", target, text)

    @commands.hybrid_command(name="joined", description="Show when a member joined.", extras={"category": "Utility information", "usage": "joined", "examples": [";joined"], "permissions": "None", "details": "Show when a member joined.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def joined(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "joined", target, text)

    @commands.hybrid_command(name="created", description="Show account creation time.", extras={"category": "Utility information", "usage": "created", "examples": [";created"], "permissions": "None", "details": "Show account creation time.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def created(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "created", target, text)

    @commands.hybrid_command(name="roles", description="List a member roles.", extras={"category": "Utility information", "usage": "roles", "examples": [";roles"], "permissions": "None", "details": "List a member roles.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def roles(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "roles", target, text)

    @commands.hybrid_command(name="voiceinfo", description="Show voice state information.", extras={"category": "Utility information", "usage": "voiceinfo", "examples": [";voiceinfo"], "permissions": "None", "details": "Show voice state information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def voiceinfo(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "voiceinfo", target, text)

    @commands.hybrid_command(name="auditlog", description="Show recent audit entries.", extras={"category": "Utility information", "usage": "auditlog", "examples": [";auditlog"], "permissions": "View Audit Log", "details": "Show recent audit entries.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def auditlog(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "auditlog", target, text)

    @commands.hybrid_command(name="invites", description="List active server invites.", extras={"category": "Utility information", "usage": "invites", "examples": [";invites"], "permissions": "Manage Guild", "details": "List active server invites.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def invites(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "invites", target, text)

    @commands.hybrid_command(name="bans", description="List server bans.", extras={"category": "Utility information", "usage": "bans", "examples": [";bans"], "permissions": "Ban Members", "details": "List server bans.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def bans(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "bans", target, text)

    @commands.hybrid_command(name="prunecheck", description="Estimate inactive members.", extras={"category": "Utility information", "usage": "prunecheck", "examples": [";prunecheck"], "permissions": "Kick Members", "details": "Estimate inactive members.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def prunecheck(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "prunecheck", target, text)

    @commands.hybrid_command(name="snowflake", description="Decode a Discord snowflake.", extras={"category": "Utility information", "usage": "snowflake", "examples": [";snowflake"], "permissions": "None", "details": "Decode a Discord snowflake.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def snowflake(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "snowflake", target, text)

    @commands.hybrid_command(name="timestamp", description="Create Discord timestamp markup.", extras={"category": "Utility information", "usage": "timestamp", "examples": [";timestamp"], "permissions": "None", "details": "Create Discord timestamp markup.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def timestamp(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "timestamp", target, text)

    @commands.hybrid_command(name="hexcolor", description="Inspect a hex colour.", extras={"category": "Utility information", "usage": "hexcolor", "examples": [";hexcolor"], "permissions": "None", "details": "Inspect a hex colour.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def hexcolor(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "hexcolor", target, text)

    @commands.hybrid_command(name="channelid", description="Show the current channel ID.", extras={"category": "Utility information", "usage": "channelid", "examples": [";channelid"], "permissions": "None", "details": "Show the current channel ID.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def channelid(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "channelid", target, text)

    @commands.hybrid_command(name="servericon", description="Show the server icon.", extras={"category": "Utility information", "usage": "servericon", "examples": [";servericon"], "permissions": "None", "details": "Show the server icon.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def servericon(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "servericon", target, text)

    @commands.hybrid_command(name="serverbanner", description="Show the server banner.", extras={"category": "Utility information", "usage": "serverbanner", "examples": [";serverbanner"], "permissions": "None", "details": "Show the server banner.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def serverbanner(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "serverbanner", target, text)

    @commands.hybrid_command(name="botinfo", description="Show bot runtime information.", extras={"category": "Utility information", "usage": "botinfo", "examples": [";botinfo"], "permissions": "None", "details": "Show bot runtime information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def botinfo(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "botinfo", target, text)

async def setup(bot): await bot.add_cog(UtilityInfo(bot))
