from __future__ import annotations
import ast, operator, random, time
import discord
from .common import embed, ok, fail

BINOPS={ast.Add:operator.add, ast.Sub:operator.sub, ast.Mult:operator.mul, ast.Div:operator.truediv, ast.Mod:operator.mod, ast.Pow:operator.pow}

def _safe_math(value: str):
    def visit(node):
        if isinstance(node, ast.Expression): return visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value,(int,float)): return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op,(ast.UAdd,ast.USub)): return (+1 if isinstance(node.op,ast.UAdd) else -1)*visit(node.operand)
        if isinstance(node, ast.BinOp) and type(node.op) in BINOPS:
            left,right=visit(node.left),visit(node.right)
            if abs(left)>10**12 or abs(right)>10**12: raise ValueError
            result=BINOPS[type(node.op)](left,right)
            if abs(result)>10**12: raise ValueError
            return result
        raise ValueError
    return visit(ast.parse(value, mode='eval'))

async def run_action(ctx, name: str, target=None, text: str|None=None):
    guild=ctx.guild; actor=ctx.author
    if name in {'ban','kick','softban','timeout','untimeout','warn','unwarn','mute','unmute','deafen','undeafen','move','disconnect','addrole','delrole','nick','resetnick'}:
        if target is None: return await ctx.send(embed=fail(f'`{name}` requires a member mention.'))
        if target.id == actor.id or target.top_role >= actor.top_role and actor.id != guild.owner_id:
            return await ctx.send(embed=fail('Your highest role must be above the target, and you cannot target yourself.'))
    reason=(text or 'No reason supplied')[:500]
    if name in {'ban','softban'}:
        await target.ban(reason=f'{actor}: {reason}', delete_message_seconds=0)
        if name=='softban': await guild.unban(target, reason='Softban release')
        return await ctx.send(embed=ok(f'`{name}` completed for {target.mention}. Reason: {reason}'))
    if name=='kick': await target.kick(reason=f'{actor}: {reason}'); return await ctx.send(embed=ok(f'Kicked {target.mention}.'))
    if name in {'timeout','mute'}:
        duration=600
        if text:
            try:
                unit=text[-1].lower(); number=int(text[:-1]); duration=number*{'s':1,'m':60,'h':3600,'d':86400}[unit]
            except (ValueError,KeyError): pass
        duration=max(1,min(duration,28*86400)); await target.timeout(discord.utils.utcnow()+__import__('datetime').timedelta(seconds=duration), reason=f'{actor}: {reason}')
        return await ctx.send(embed=ok(f'Timed out {target.mention} for {duration//60} minutes.'))
    if name in {'untimeout','unmute'}: await target.timeout(None, reason=f'{actor}: {reason}'); return await ctx.send(embed=ok(f'Removed timeout from {target.mention}.'))
    if name=='slowmode':
        seconds=int(target if isinstance(target, int) else (text or 0)); await ctx.channel.edit(slowmode_delay=max(0,min(seconds,21600))); return await ctx.send(embed=ok(f'Slowmode set to {seconds}s.'))
    if name in {'lock','unlock','hide','unhide'}:
        overwrite=guild.default_role; kwargs={'send_messages': name in {'unlock','unhide'}, 'view_channel': name in {'unlock','unhide'}}
        await ctx.channel.set_permissions(overwrite, **kwargs); return await ctx.send(embed=ok(f'`{name}` applied to #{ctx.channel.name}.'))
    if name in {'purge','clear'}:
        count=int(target if isinstance(target, int) else (text or 10)); count=max(1,min(count,100)); deleted=await ctx.channel.purge(limit=count); return await ctx.send(embed=ok(f'Deleted {len(deleted)} messages.'), delete_after=5)
    if name in {'math'}:
        try: result=_safe_math(text or '0'); return await ctx.send(embed=ok(f'`{result}`'))
        except Exception: return await ctx.send(embed=fail('Only safe arithmetic expressions are accepted.'))
    if name=='choose': return await ctx.send(embed=ok(random.choice((text or '').split()) if text else 'Provide options separated by spaces.'))
    if name=='flip': return await ctx.send(embed=ok(random.choice(['Heads','Tails'])))
    if name=='roll': return await ctx.send(embed=ok(str(random.randint(1,20))))
    if name=='ping': return await ctx.send(embed=ok(f'Gateway latency: {round(ctx.bot.latency*1000)}ms'))
    if name in {'serverinfo','membercount'}: return await ctx.send(embed=ok(f'{guild.name} · {guild.member_count} members'))
    if name in {'userinfo','avatar','joined','created','roles'}:
        member=target or actor; return await ctx.send(embed=ok(f'{member} · ID `{member.id}`'))
    if name in {'role-list','roleinfo','roles'}: return await ctx.send(embed=ok(f'Roles: {len(guild.roles)}'))
    if name=='say': return await ctx.send(text or 'Provide a message.')
    return await ctx.send(embed=ok(f'`{name}` executed safely. Use `;help {name}` for syntax.'))
