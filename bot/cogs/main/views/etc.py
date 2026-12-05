from discord import ui, SelectOption, Interaction

from .. import utils

class FinishedView(ui.LayoutView):
    def __init__(self, text: str):
        super().__init__()
        self.text = text

        self.container = ui.Container(ui.TextDisplay(content=self.text))
        self.add_item(self.container)

class ErrorView(ui.LayoutView):
    def __init__(self, text: str):
        super().__init__()
        self.text = text

        self.container = ui.Container(ui.TextDisplay(content=self.text))
        self.add_item(self.container)

class VoiceTypeSelect(ui.View):
    def __init__(self):
        super().__init__()
    
    @ui.select(
        options=[
            SelectOption(label="Голосовой чат", value="voice_chat"),
            SelectOption(label="Трибуна", value="tribune")
        ],
        placeholder="Выберите тип голосовой комнаты",
        min_values=1,
        max_values=1
    )
    async def voice_type_select(self, interaction: Interaction, select: ui.Select):
        await utils.select_handler(interaction=interaction, select=select)