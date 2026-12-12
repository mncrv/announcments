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
