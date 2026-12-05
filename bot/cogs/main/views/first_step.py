from discord import ui, SelectOption, Interaction

from .. import utils

class FirstStep(ui.View):
    def __init__(self):
        super().__init__()

    @ui.select(
        options=[
            SelectOption(label="Ивент", value="event"),
            SelectOption(label="Кино", value="cinema")
        ],
        placeholder="Выберите тип ивента",
        min_values=1,
        max_values=1,
    )
    async def select_type(self, interaction: Interaction, select: ui.Select):
        await utils.select_handler(interaction=interaction, select=select)