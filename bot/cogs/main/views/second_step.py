from discord import ui, SelectOption, Interaction

from .. import utils

class SecondStep(ui.View):
    def __init__(self):
        super().__init__()

    @ui.select(
        options=[
            *[SelectOption(label=name, value=name) for name in utils.get_templates_list()["AnnouncmentViews"].keys()],
            SelectOption(label="Свой шаблон", value="own_template")
        ],
        placeholder="Выберите шаблон для описания",
        min_values=1,
        max_values=1,
    )
    async def select_type(self, interaction: Interaction, select: ui.Select):
        await utils.select_handler(interaction=interaction, select=select)