from __future__ import annotations
import discord
from discord.ext import commands
from .common import embed, ok, fail, require_guild
from .actions import run_action

class UtilityTools(commands.Cog):
    def __init__(self, bot): self.bot = bot

    @commands.hybrid_command(name="say", description="Send a message as the bot.", extras={"category": "Utility tools", "usage": "say <target>", "examples": [";say"], "permissions": "Manage Messages", "details": "Send a message as the bot.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def say(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "say", target, text)

    @commands.hybrid_command(name="embed", description="Send a formatted embed.", extras={"category": "Utility tools", "usage": "embed <target>", "examples": [";embed"], "permissions": "Manage Messages", "details": "Send a formatted embed.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def embed(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "embed", target, text)

    @commands.hybrid_command(name="poll", description="Create a reaction-free poll embed.", extras={"category": "Utility tools", "usage": "poll <target>", "examples": [";poll"], "permissions": "Manage Messages", "details": "Create a reaction-free poll embed.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def poll(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "poll", target, text)

    @commands.hybrid_command(name="remind", description="Create a reminder.", extras={"category": "Utility tools", "usage": "remind <target>", "examples": [";remind"], "permissions": "None", "details": "Create a reminder.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def remind(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "remind", target, text)

    @commands.hybrid_command(name="reminders", description="List your reminders.", extras={"category": "Utility tools", "usage": "reminders", "examples": [";reminders"], "permissions": "None", "details": "List your reminders.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def reminders(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "reminders", target, text)

    @commands.hybrid_command(name="cancelreminder", description="Cancel a reminder.", extras={"category": "Utility tools", "usage": "cancelreminder", "examples": [";cancelreminder"], "permissions": "None", "details": "Cancel a reminder.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def cancelreminder(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "cancelreminder", target, text)

    @commands.hybrid_command(name="afk", description="Set an AFK status.", extras={"category": "Utility tools", "usage": "afk <target>", "examples": [";afk"], "permissions": "None", "details": "Set an AFK status.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def afk(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "afk", target, text)

    @commands.hybrid_command(name="afk-clear", description="Clear your AFK status.", extras={"category": "Utility tools", "usage": "afk-clear", "examples": [";afk-clear"], "permissions": "None", "details": "Clear your AFK status.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def afk_clear(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "afk_clear", target, text)

    @commands.hybrid_command(name="snipe", description="Show the last deleted message.", extras={"category": "Utility tools", "usage": "snipe", "examples": [";snipe"], "permissions": "Manage Messages", "details": "Show the last deleted message.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def snipe(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "snipe", target, text)

    @commands.hybrid_command(name="editsnipe", description="Show the last edited message.", extras={"category": "Utility tools", "usage": "editsnipe", "examples": [";editsnipe"], "permissions": "Manage Messages", "details": "Show the last edited message.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def editsnipe(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "editsnipe", target, text)

    @commands.hybrid_command(name="math", description="Evaluate a safe arithmetic expression.", extras={"category": "Utility tools", "usage": "math <target>", "examples": [";math"], "permissions": "None", "details": "Evaluate a safe arithmetic expression.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def math(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "math", target, text)

    @commands.hybrid_command(name="qr", description="Generate a QR code.", extras={"category": "Utility tools", "usage": "qr <target>", "examples": [";qr"], "permissions": "None", "details": "Generate a QR code.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def qr(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "qr", target, text)

    @commands.hybrid_command(name="choose", description="Choose from supplied options.", extras={"category": "Utility tools", "usage": "choose", "examples": [";choose"], "permissions": "None", "details": "Choose from supplied options.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def choose(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "choose", target, text)

    @commands.hybrid_command(name="roll", description="Roll dice.", extras={"category": "Utility tools", "usage": "roll", "examples": [";roll"], "permissions": "None", "details": "Roll dice.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def roll(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "roll", target, text)

    @commands.hybrid_command(name="flip", description="Flip a coin.", extras={"category": "Utility tools", "usage": "flip", "examples": [";flip"], "permissions": "None", "details": "Flip a coin.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def flip(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "flip", target, text)

    @commands.hybrid_command(name="8ball", description="Ask the magic 8-ball.", extras={"category": "Utility tools", "usage": "8ball", "examples": [";8ball"], "permissions": "None", "details": "Ask the magic 8-ball.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def cmd_8ball(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "cmd_8ball", target, text)

    @commands.command(name="userinfo-json", description="Export user information as JSON.", extras={"category": "Utility tools", "usage": "userinfo-json", "examples": [";userinfo-json"], "permissions": "None", "details": "Export user information as JSON.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def userinfo_json(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "userinfo_json", target, text)

    @commands.command(name="server-json", description="Export server information as JSON.", extras={"category": "Utility tools", "usage": "server-json", "examples": [";server-json"], "permissions": "None", "details": "Export server information as JSON.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def server_json(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "server_json", target, text)

    @commands.command(name="invite", description="Show the bot invite link.", extras={"category": "Utility tools", "usage": "invite", "examples": [";invite"], "permissions": "None", "details": "Show the bot invite link.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def invite(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "invite", target, text)

    @commands.command(name="support", description="Show support information.", extras={"category": "Utility tools", "usage": "support", "examples": [";support"], "permissions": "None", "details": "Show support information.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def support(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "support", target, text)

    @commands.command(name="uptime", description="Show bot uptime.", extras={"category": "Utility tools", "usage": "uptime", "examples": [";uptime"], "permissions": "None", "details": "Show bot uptime.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def uptime(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "uptime", target, text)

    @commands.command(name="ping", description="Show gateway latency.", extras={"category": "Utility tools", "usage": "ping", "examples": [";ping"], "permissions": "None", "details": "Show gateway latency.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def ping(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "ping", target, text)

    @commands.command(name="help-category", description="Show commands in a category.", extras={"category": "Utility tools", "usage": "help-category", "examples": [";help-category"], "permissions": "None", "details": "Show commands in a category.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def help_category(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "help_category", target, text)

    @commands.command(name="commandstats", description="Show command usage statistics.", extras={"category": "Utility tools", "usage": "commandstats", "examples": [";commandstats"], "permissions": "None", "details": "Show command usage statistics.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def commandstats(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "commandstats", target, text)

    @commands.command(name="health", description="Show bot health diagnostics.", extras={"category": "Utility tools", "usage": "health", "examples": [";health"], "permissions": "None", "details": "Show bot health diagnostics.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def health(self, ctx, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await run_action(ctx, "health", target, text)

async def setup(bot): await bot.add_cog(UtilityTools(bot))
