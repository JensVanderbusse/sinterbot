import discord
from discord import app_commands
from datetime import datetime
from collections import defaultdict
import random
import os
TOKEN = os.getenv("DISCORD_TOKEN")

gebruikers_vragen = defaultdict(int)

class MyClient(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = MyClient()

# Teller per dag
vraag_teller = {
    "datum": None,
    "aantal": 0
}

def get_antwoord(user_id, user_name):
    vandaag = datetime.now().date()

    # Reset teller als dag veranderd is
    if vraag_teller["datum"] != vandaag:
        vraag_teller["datum"] = vandaag
        vraag_teller["aantal"] = 0

    vraag_teller["aantal"] += 0
    aantal = vraag_teller["aantal"]

    # 👤 Persoonlijke 5% kans voor specifieke users
    if user_name.lower() == "diplodocusplop":
        if random.randint(1, 100) <= 5:
            return "Voor jou niets dit jaar, alles gaat naar Alexis"
    if user_name.lower() == "bobjekoffie":
        if random.randint(1, 100) <= 5:
            return "Voor jou niets dit jaar, alles gaat naar Jana"

    # 😡 Reacties op herhaald vragen (globaal per dag)
    if aantal == 3:
        return "Stop met vragen of je vliegt in de zak! 🎅👜"
    if aantal == 4:
        return "Je begint vervelend te worden..."
    elif aantal == 5:
        return "Serieus, stop daarmee."
    elif aantal == 6:
        return "De Pieten worden zenuwachtig."
    elif aantal == 7:
        return "Nog één keer en ik stuur de roe."
    elif aantal == 8:
        return "Hou daar nu eens mee op!"
    elif aantal == 9:
        return "Dit is niet grappig meer."
    elif aantal == 10:
        return "Ik meen het. Stop."
    elif aantal == 11:
        return "De Sint zal in Spanje blijven dit jaar."
    elif aantal >= 12:
        return "..."
    
    # 🎯 4% kans op "Sinterklaas leest mee..."
    if random.randint(1, 100) <= 4:
        return "Sinterklaas leest mee. Altijd. 👀"

    # 🎁 Normale boodschap
    sinterklaas_dag = datetime(vandaag.year, 12, 6).date()
    vijf_dec = datetime(vandaag.year, 12, 5).date()

    if vandaag == sinterklaas_dag:
        boodschap = "Het is Sinterklaas vandaag! 🎁"
    elif vandaag == vijf_dec:
        boodschap = "Morgen Sinterklaas. Zet je schoentje maar al klaar! 👞🥕"
    elif vandaag > sinterklaas_dag:
        volgend_jaar = datetime(vandaag.year + 1, 12, 6).date()
        nachten = (volgend_jaar - vandaag).days
        boodschap = f"Nog {nachten} nachten slapen tot Sinterklaas! 🎁"
    else:
        nachten = (sinterklaas_dag - vandaag).days
        boodschap = f"Nog {nachten} nachten slapen tot Sinterklaas! 🎁"

    return boodschap


@client.tree.command(name="sinterklaas", description="Hoeveel nachten tot Sinterklaas?")
async def sinterklaas_command(interaction: discord.Interaction):
    antwoord = get_antwoord(interaction.user.id, interaction.user.name)
    await interaction.response.send_message(antwoord)

client.run(TOKEN)

# if __name__ == "__main__":
#     for i in range(1, 15):
#         antwoord = get_antwoord(user_id=123, user_name="diplodocusplop")
#         print(f"[{i}] {antwoord}")