import discord
from discord.ext import commands
from discord.ui import View, Select

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# --- Menu déroulant personnalisé ---
class TicketSelect(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Ticket Owner", description="Demande de décal ect", emoji="🎫"),
            discord.SelectOption(label="Géstion abus", description="Abus de permission", emoji="⚠️"),
            discord.SelectOption(label="Partenariat", description="Demande de partenariat", emoji="🤝"),
            discord.SelectOption(label="Géstion staff", description="Pour toute demande de rankup", emoji="👑"),
        ]
        super().__init__(placeholder="Choisissez une catégorie de ticket…", min_values=1, max_values=1, options=options)

    async def callback(self, interaction: discord.Interaction):
        category = discord.utils.get(interaction.guild.categories, name="Tickets")
        if category is None:
            category = await interaction.guild.create_category("Tickets")

        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
            interaction.guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True),
        }

        # Création du salon
        channel = await category.create_text_channel(
            name=f"ticket-{interaction.user.name}",
            overwrites=overwrites
        )

        embed = discord.Embed(
            title=f"🎫 Ticket - {interaction.user.display_name}",
            description=(
                f"Merci d'avoir ouvert un ticket dans la catégorie **{self.values[0]}**.\n"
                f"Un membre du staff viendra vous aider rapidement !"
            ),
            color=discord.Color.blurple()
        )
        embed.set_thumbnail(url=interaction.user.display_avatar.url)
        embed.set_image(url="https://i.pinimg.com/originals/95/75/eb/9575eb53737268e3ec213d6d8230037c.gif")

        await channel.send(content=f"{interaction.user.mention}", embed=embed)
        await interaction.response.send_message(
            f"✅ Votre ticket a été créé ici : {channel.mention}",
            ephemeral=True
        )

# --- View contenant le Select ---
class TicketView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(TicketSelect())

# --- Commande pour envoyer le panneau de tickets ---
@bot.command()
async def ticket(ctx):
    embed = discord.Embed(
        title="🌸 Suki Ticket",
        description="Choisissez une catégorie dans le menu ci-dessous pour créer un ticket.",
        color=discord.Color.green()
    )
    embed.set_image(url="https://i.pinimg.com/originals/d8/07/64/d807644243868fc0ea1354bf8ff880bf.gif")

    await ctx.send(embed=embed, view=TicketView())

# ⚠️ Ton token (NE LE PARTAGE PAS PUBLIQUEMENT)
bot.run("MTQwNjM4Nzk4NTk4NDkxMzU1MQ.GpuH2u.QrweUuTknDOp4ZCw2Z7Whg9OiSvB2gupL0WTwA")
