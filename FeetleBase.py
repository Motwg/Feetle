import discord
from discord.ext import commands

import constants


class FeetleBase(commands.Bot):
    def __init__(self, *, intents=None, command_prefix=None, **options):
        if intents is None:
            intents = discord.Intents.default()
            intents.message_content = True
        if command_prefix is None:
            command_prefix = '!'
        super().__init__(
            intents=intents,
            command_prefix=command_prefix,
            **options
        )

    async def on_ready(self):
        print(f'Logged in as {self.user}')
        await self.sync_commands()

    async def sync_commands(self):
        try:
            guild = discord.Object(id=constants.DEV_GUILD_ID)
            await self.load_extension('commands.FeetleCommands')
            await self.load_extension('commands.HandleCommands')

            self.tree.copy_global_to(guild=guild)
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands to guild {guild.id}')
        except Exception as e:
            print(f'Exception encountered while syncing: {e}')

    # async def on_message(self, msg: discord.Message):
    #     if msg.author == self.user:
    #         return

    async def on_reaction_add(self, reaction: discord.Reaction, user: discord.User):
        if user == self.user:
            return
        if any(map(lambda x: str(reaction).lower().find(x),
                   ('feet', 'foot', 'paw'))):
            print(f'Adding to: {reaction}, {reaction.emoji}')
            await reaction.message.add_reaction(reaction.emoji)
        if any(map(lambda x: str(reaction).lower().find(x),
                   'hand')):
            print(f'Adding to: {reaction}, {reaction.emoji}')
            await reaction.message.add_reaction(reaction.emoji)
