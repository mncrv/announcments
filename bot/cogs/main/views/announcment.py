from discord import ui, MediaGalleryItem, SeparatorSpacing

from dotenv import dotenv_values
from .. import utils

config = dotenv_values("./bot/.env")

class AnnouncmentView(ui.LayoutView):
    def __init__(self, image_url: str = config["EVENT_DAY_IMAGE_LINK"] if utils.is_time_in_range(4, 16) else config["EVENT_NIGHT_IMAGE_LINK"], main_text: str = "", secondary_text: str = ""):
        super().__init__() 
        self.text1 = main_text
        self.text2 = secondary_text
        self.image_url = image_url

        self.container = ui.Container()

        self.gallery = ui.MediaGallery(MediaGalleryItem(self.image_url))
        self.container.add_item(self.gallery)
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.container.add_item(ui.TextDisplay(self.text1[0]))
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.container.add_item(ui.TextDisplay(self.text2))
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.add_item(ui.TextDisplay(content="<@&1158520882109632726>"))
        self.add_item(self.container)