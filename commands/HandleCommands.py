import asyncio
from random import choice

import discord
from discord import app_commands

from utils import load_images


class HandleCommands(app_commands.Group):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.images = load_images('hands')
        print(f'Loaded {len(self.images)} hands images')

    @app_commands.command(name='start-game', description='Start handle game!')
    @app_commands.checks.cooldown(1, 10.0, key=lambda i: i.guild_id)
    async def start_game(self, interaction: discord.Interaction):
        file = choice(list(self.images.items()))
        channel = interaction.channel
        character = file[1].get('name')
        print(file, channel, character)
        await interaction.response.send_message(content='Ok!', ephemeral=True)
        await channel.send(
            file=discord.File(file[0]),
            content='Whose these hands?!'
        )

        def check(msg: discord.Message):
            return msg.content.strip().lower() == character.strip().lower() and msg.channel == channel
        try:
            answer = await interaction.client.wait_for('message', timeout=300.0, check=check)
        except asyncio.TimeoutError:
            await channel.send(f'It was {character}!')
        else:
            await channel.send(f'Good job {answer.author.nick}! This is {character}!')

    @app_commands.command(name='hand', description='Get your favorite hands!')
    async def get_img(self, interaction: discord.Interaction):
        file = choice(list(self.images.items()))
        print(file)
        await interaction.response.send_message(file=discord.File(file[0]))


async def setup(bot):
    bot.tree.add_command(HandleCommands(name='handle', default_permissions=discord.Permissions(2147518528)))
