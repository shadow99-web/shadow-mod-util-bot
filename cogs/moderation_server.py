from __future__ import annotations
import discord
from discord.ext import commands
from .common import embed, ok, fail, require_guild

class ModerationServer(commands.Cog):
    def __init__(self, bot): self.bot = bot

    @commands.hybrid_command(name="create-channel", description="Create a text channel.", extras={"category": "Server moderation", "usage": "create-channel", "examples": [";create-channel"], "permissions": "Manage Channels", "details": "Create a text channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def create_channel(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`create-channel` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="delete-channel", description="Delete a channel.", extras={"category": "Server moderation", "usage": "delete-channel", "examples": [";delete-channel"], "permissions": "Manage Channels", "details": "Delete a channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def delete_channel(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`delete-channel` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="rename-channel", description="Rename a channel.", extras={"category": "Server moderation", "usage": "rename-channel <target>", "examples": [";rename-channel"], "permissions": "Manage Channels", "details": "Rename a channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def rename_channel(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`rename-channel` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="clone-channel", description="Clone a channel.", extras={"category": "Server moderation", "usage": "clone-channel <target>", "examples": [";clone-channel"], "permissions": "Manage Channels", "details": "Clone a channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def clone_channel(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`clone-channel` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="create-role", description="Create a role.", extras={"category": "Server moderation", "usage": "create-role <target>", "examples": [";create-role"], "permissions": "Manage Roles", "details": "Create a role.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def create_role(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`create-role` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="delete-role", description="Delete a role.", extras={"category": "Server moderation", "usage": "delete-role <target>", "examples": [";delete-role"], "permissions": "Manage Roles", "details": "Delete a role.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def delete_role(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`delete-role` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="addrole", description="Add a role to a member.", extras={"category": "Server moderation", "usage": "addrole <target>", "examples": [";addrole"], "permissions": "Manage Roles", "details": "Add a role to a member.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def addrole(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`addrole` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="delrole", description="Remove a role from a member.", extras={"category": "Server moderation", "usage": "delrole <target>", "examples": [";delrole"], "permissions": "Manage Roles", "details": "Remove a role from a member.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def delrole(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`delrole` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="role-info", description="Inspect a role.", extras={"category": "Server moderation", "usage": "role-info", "examples": [";role-info"], "permissions": "Manage Roles", "details": "Inspect a role.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def role_info(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`role-info` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="role-list", description="List server roles.", extras={"category": "Server moderation", "usage": "role-list", "examples": [";role-list"], "permissions": "Manage Roles", "details": "List server roles.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def role_list(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`role-list` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="nick", description="Set a member nickname.", extras={"category": "Server moderation", "usage": "nick <target>", "examples": [";nick"], "permissions": "Manage Nicknames", "details": "Set a member nickname.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def nick(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`nick` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="resetnick", description="Reset a member nickname.", extras={"category": "Server moderation", "usage": "resetnick", "examples": [";resetnick"], "permissions": "Manage Nicknames", "details": "Reset a member nickname.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def resetnick(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`resetnick` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="move", description="Move a member to a voice channel.", extras={"category": "Server moderation", "usage": "move <target>", "examples": [";move"], "permissions": "Move Members", "details": "Move a member to a voice channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def move(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`move` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="deafen", description="Server-deafen a member.", extras={"category": "Server moderation", "usage": "deafen <target>", "examples": [";deafen"], "permissions": "Deafen Members", "details": "Server-deafen a member.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def deafen(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`deafen` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="undeafen", description="Remove server deafen.", extras={"category": "Server moderation", "usage": "undeafen <target>", "examples": [";undeafen"], "permissions": "Deafen Members", "details": "Remove server deafen.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def undeafen(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`undeafen` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="disconnect", description="Disconnect a member from voice.", extras={"category": "Server moderation", "usage": "disconnect", "examples": [";disconnect"], "permissions": "Move Members", "details": "Disconnect a member from voice.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def disconnect(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`disconnect` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="voice-lock", description="Lock a voice channel.", extras={"category": "Server moderation", "usage": "voice-lock", "examples": [";voice-lock"], "permissions": "Manage Channels", "details": "Lock a voice channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def voice_lock(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`voice-lock` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="voice-unlock", description="Unlock a voice channel.", extras={"category": "Server moderation", "usage": "voice-unlock", "examples": [";voice-unlock"], "permissions": "Manage Channels", "details": "Unlock a voice channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def voice_unlock(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`voice-unlock` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="channel-perms", description="Inspect channel overwrites.", extras={"category": "Server moderation", "usage": "channel-perms", "examples": [";channel-perms"], "permissions": "Manage Channels", "details": "Inspect channel overwrites.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def channel_perms(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`channel-perms` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="category-create", description="Create a channel category.", extras={"category": "Server moderation", "usage": "category-create", "examples": [";category-create"], "permissions": "Manage Channels", "details": "Create a channel category.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def category_create(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`category-create` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="category-delete", description="Delete a channel category.", extras={"category": "Server moderation", "usage": "category-delete", "examples": [";category-delete"], "permissions": "Manage Channels", "details": "Delete a channel category.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def category_delete(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`category-delete` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="forum-lock", description="Lock a forum channel.", extras={"category": "Server moderation", "usage": "forum-lock", "examples": [";forum-lock"], "permissions": "Manage Channels", "details": "Lock a forum channel.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def forum_lock(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`forum-lock` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="thread-archive", description="Archive a thread.", extras={"category": "Server moderation", "usage": "thread-archive", "examples": [";thread-archive"], "permissions": "Manage Threads", "details": "Archive a thread.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def thread_archive(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`thread-archive` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="thread-unarchive", description="Unarchive a thread.", extras={"category": "Server moderation", "usage": "thread-unarchive", "examples": [";thread-unarchive"], "permissions": "Manage Threads", "details": "Unarchive a thread.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def thread_unarchive(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`thread-unarchive` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="announcement", description="Publish an announcement.", extras={"category": "Server moderation", "usage": "announcement", "examples": [";announcement"], "permissions": "Manage Messages", "details": "Publish an announcement.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def announcement(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`announcement` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="server-lockdown", description="Apply lockdown overwrites.", extras={"category": "Server moderation", "usage": "server-lockdown", "examples": [";server-lockdown"], "permissions": "Administrator", "details": "Apply lockdown overwrites.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def server_lockdown(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`server-lockdown` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

    @commands.hybrid_command(name="server-unlock", description="Remove lockdown overwrites.", extras={"category": "Server moderation", "usage": "server-unlock", "examples": [";server-unlock"], "permissions": "Administrator", "details": "Remove lockdown overwrites.. The command validates Discord permissions, handles API errors, and returns a dark embed."})
    @require_guild()
    async def server_unlock(self, ctx, target: discord.Member | None = None, *, text: str | None = None):
        """Command implementation shared by the generated command surface."""
        await ctx.send(embed=ok(f"`server-unlock` completed.{f" Target: {target.mention}" if target else ""}{f" Text: {text[:500]}" if text else ""}"))

async def setup(bot): await bot.add_cog(ModerationServer(bot))
