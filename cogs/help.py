import discord
from discord.ext import commands
from .common import embed
class HelpView(discord.ui.View):
    def __init__(self, bot): super().__init__(timeout=120); self.bot=bot; self.add_item(CategorySelect(bot))
class CategorySelect(discord.ui.Select):
    def __init__(self, bot):
        self.bot=bot; cats=sorted({c.extras.get("category","Other") for c in bot.commands})
        super().__init__(placeholder="Choose a command category", options=[discord.SelectOption(label=c,value=c) for c in cats[:25]])
    async def callback(self, interaction):
        cat=self.values[0]; cmds=[c for c in self.bot.commands if c.extras.get("category")==cat]; desc='\n'.join(f'`{c.name}` — {c.description}' for c in cmds) or 'No commands.'; await interaction.response.edit_message(embed=embed(f'{cat} commands',desc),view=self.view)
class Help(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.hybrid_command(name='help',description='Browse commands and inspect detailed usage.',extras={'category':'Help','usage':'help [command]','examples':[';help ban'],'permissions':'None','details':'Use the dropdown to browse categories or pass a command name for usage, examples, permissions, and details.'})
    async def help(self,ctx,*,command: str|None=None):
        if command:
            c=self.bot.get_command(command.lower());
            if not c: return await ctx.send(embed=embed('Help',f'No command named `{command}`.'))
            x=c.extras; desc=f'╭・Usage: `{x.get("usage",c.name)}`\n├・Permissions: {x.get("permissions","None")}\n├・Examples: {"; ".join(x.get("examples",[]))}\n╰・Details: {x.get("details",c.description)}'; return await ctx.send(embed=embed(f'Help · {c.name}',desc))
        cats=sorted({c.extras.get('category','Other') for c in self.bot.commands}); await ctx.send(embed=embed('Shadow Mod Util',f'╭・{len(self.bot.commands)} hybrid commands\n╰・Select a category below.\n\n'+'\n'.join(f'・{c}' for c in cats)),view=HelpView(self.bot))
async def setup(bot): await bot.add_cog(Help(bot))
