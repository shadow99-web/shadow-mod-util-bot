from __future__ import annotations
import asyncio
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import aiosqlite

import main
from cogs.actions import _safe_math


class BotRegressionTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.old_db = main.DB_PATH
        main.DB_PATH = Path(self.tempdir.name) / "bot.db"
        await main.init_db()
        self.bot = main.ShadowBot()
        self.bot._connection.user = SimpleNamespace(id=999, mention="<@999>")
        for extension in ("cogs.help", "cogs.owner_noprefix", "cogs.moderation_core", "cogs.moderation_server", "cogs.utility_info", "cogs.utility_tools"):
            await self.bot.load_extension(extension)

    async def asyncTearDown(self):
        await self.bot.close()
        main.DB_PATH = self.old_db
        self.tempdir.cleanup()

    def message(self, content, user_id=123):
        return SimpleNamespace(guild=SimpleNamespace(id=7), author=SimpleNamespace(id=user_id), content=content)

    async def test_commands_and_metadata_load(self):
        self.assertEqual(len(self.bot.commands), 109)
        self.assertEqual(len(self.bot.tree.get_commands()), 100)
        for command in self.bot.commands:
            self.assertTrue({"category", "usage", "examples", "permissions", "details"} <= set(command.extras))

    async def test_default_custom_and_owner_prefixes(self):
        default = await main.get_prefix(self.bot, self.message(";ping"))
        self.assertIn(";", default)
        async with aiosqlite.connect(main.DB_PATH) as db:
            await db.execute("INSERT INTO guild_settings(guild_id,prefix) VALUES(7,'!')")
            await db.commit()
        custom = await main.get_prefix(self.bot, self.message("!ping"))
        self.assertIn("!", custom)
        self.bot.owner_ids = {123}
        owner = await main.get_prefix(self.bot, self.message("ping"))
        self.assertEqual(owner[0], "")

    async def test_safe_math(self):
        self.assertEqual(_safe_math("2 + 3 * 4"), 14)
        with self.assertRaises(ValueError):
            _safe_math("__import__('os').system('id')")


if __name__ == "__main__":
    unittest.main()
