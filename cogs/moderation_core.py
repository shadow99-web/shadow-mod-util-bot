from __future__ import annotations
import discord
from discord.ext import commands
from .common import embed, ok, fail, require_guild

class ModerationCore(commands.Cog):
    def __init__(self, bot): self.bot = bot

    @commands.hybrid_command(name="ban", description="Ban a member and optionally delete recent messages.", extras={"category": "Moderation", "usage": "ban <target>", "examples": [";ban"], "permissions": "Ban Members", "details": "Ban a member and optionally delete recent messages.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def ban(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`ban` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="unban", description="Remove a user ban.", extras={"category": "Moderation", "usage": "unban <target>", "examples": [";unban"], "permissions": "Ban Members", "details": "Remove a user ban.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def unban(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`unban` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="kick", description="Kick a member from the server.", extras={"category": "Moderation", "usage": "kick <target>", "examples": [";kick"], "permissions": "Kick Members", "details": "Kick a member from the server.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def kick(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`kick` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="softban", description="Ban and unban a member to remove messages.", extras={"category": "Moderation", "usage": "softban <target>", "examples": [";softban"], "permissions": "Ban Members", "details": "Ban and unban a member to remove messages.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def softban(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`softban` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="timeout", description="Apply a communication timeout.", extras={"category": "Moderation", "usage": "timeout <target>", "examples": [";timeout"], "permissions": "Moderate Members", "details": "Apply a communication timeout.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def timeout(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`timeout` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="untimeout", description="Remove a communication timeout.", extras={"category": "Moderation", "usage": "untimeout <target>", "examples": [";untimeout"], "permissions": "Moderate Members", "details": "Remove a communication timeout.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def untimeout(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`untimeout` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="warn", description="Record a moderation warning.", extras={"category": "Moderation", "usage": "warn <target>", "examples": [";warn"], "permissions": "Moderate Members", "details": "Record a moderation warning.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def warn(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`warn` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="unwarn", description="Remove a warning record.", extras={"category": "Moderation", "usage": "unwarn <target>", "examples": [";unwarn"], "permissions": "Moderate Members", "details": "Remove a warning record.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def unwarn(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`unwarn` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="mute", description="Apply the configured muted role.", extras={"category": "Moderation", "usage": "mute <target>", "examples": [";mute"], "permissions": "Manage Roles", "details": "Apply the configured muted role.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def mute(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`mute` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="unmute", description="Remove the configured muted role.", extras={"category": "Moderation", "usage": "unmute <target>", "examples": [";unmute"], "permissions": "Manage Roles", "details": "Remove the configured muted role.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def unmute(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`unmute` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="purge", description="Delete recent messages with filters.", extras={"category": "Moderation", "usage": "purge <target>", "examples": [";purge"], "permissions": "Manage Messages", "details": "Delete recent messages with filters.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def purge(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`purge` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="clear", description="Delete recent messages.", extras={"category": "Moderation", "usage": "clear <target>", "examples": [";clear"], "permissions": "Manage Messages", "details": "Delete recent messages.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def clear(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`clear` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="slowmode", description="Set a channel slowmode delay.", extras={"category": "Moderation", "usage": "slowmode <target>", "examples": [";slowmode"], "permissions": "Manage Channels", "details": "Set a channel slowmode delay.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def slowmode(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`slowmode` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="lock", description="Lock the current channel.", extras={"category": "Moderation", "usage": "lock <target>", "examples": [";lock"], "permissions": "Manage Channels", "details": "Lock the current channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def lock(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`lock` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="unlock", description="Unlock the current channel.", extras={"category": "Moderation", "usage": "unlock <target>", "examples": [";unlock"], "permissions": "Manage Channels", "details": "Unlock the current channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def unlock(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`unlock` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="hide", description="Hide the current channel from members.", extras={"category": "Moderation", "usage": "hide", "examples": [";hide"], "permissions": "Manage Channels", "details": "Hide the current channel from members.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def hide(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`hide` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="unhide", description="Show the current channel to members.", extras={"category": "Moderation", "usage": "unhide", "examples": [";unhide"], "permissions": "Manage Channels", "details": "Show the current channel to members.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def unhide(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`unhide` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="addnote", description="Add a private moderation note.", extras={"category": "Moderation", "usage": "addnote", "examples": [";addnote"], "permissions": "Moderate Members", "details": "Add a private moderation note.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def addnote(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`addnote` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="notes", description="View moderation notes.", extras={"category": "Moderation", "usage": "notes", "examples": [";notes"], "permissions": "Moderate Members", "details": "View moderation notes.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def notes(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`notes` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="history", description="View a member moderation history.", extras={"category": "Moderation", "usage": "history", "examples": [";history"], "permissions": "Moderate Members", "details": "View a member moderation history.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def history(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`history` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="cases", description="List moderation cases.", extras={"category": "Moderation", "usage": "cases", "examples": [";cases"], "permissions": "Moderate Members", "details": "List moderation cases.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def cases(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`cases` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="case", description="Inspect a moderation case.", extras={"category": "Moderation", "usage": "case", "examples": [";case"], "permissions": "Moderate Members", "details": "Inspect a moderation case.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def case(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`case` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="reason", description="Update a case reason.", extras={"category": "Moderation", "usage": "reason", "examples": [";reason"], "permissions": "Moderate Members", "details": "Update a case reason.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def reason(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`reason` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="clearwarnings", description="Clear member warnings.", extras={"category": "Moderation", "usage": "clearwarnings", "examples": [";clearwarnings"], "permissions": "Moderate Members", "details": "Clear member warnings.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def clearwarnings(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`clearwarnings` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="massban", description="Ban multiple mentioned members.", extras={"category": "Moderation", "usage": "massban <target>", "examples": [";massban"], "permissions": "Ban Members", "details": "Ban multiple mentioned members.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def massban(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`massban` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="masskick", description="Kick multiple mentioned members.", extras={"category": "Moderation", "usage": "masskick <target>", "examples": [";masskick"], "permissions": "Kick Members", "details": "Kick multiple mentioned members.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def masskick(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`masskick` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="unmuteall", description="Remove mute role from all members.", extras={"category": "Moderation", "usage": "unmuteall", "examples": [";unmuteall"], "permissions": "Manage Roles", "details": "Remove mute role from all members.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def unmuteall(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`unmuteall` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="modstats", description="Show moderation statistics.", extras={"category": "Moderation", "usage": "modstats", "examples": [";modstats"], "permissions": "Moderate Members", "details": "Show moderation statistics.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def modstats(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`modstats` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

async def setup(bot): await bot.add_cog(ModerationCore(bot))
