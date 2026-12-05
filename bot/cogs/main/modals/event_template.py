from discord import ui, TextStyle, Interaction

from .. import utils, views

class EventTemplateModal(ui.Modal, title="Заполните шаблон"):
    def __init__(self, voice_type: str = "voice_chat"):
        super().__init__()
        self.voice_type = voice_type
    
    name = ui.TextInput(
        label="Название:",
        placeholder="Введите название...",
        style=TextStyle.paragraph
    )
    description = ui.TextInput(
        label="Описание:",
        placeholder="Введите описание...",
        style=TextStyle.paragraph
    )
    time = ui.TextInput(
        label="Время проведения ивента (по МСК, UTC+3):",
        placeholder="10.01.2026 12:30"
    )
    image = ui.TextInput(
        label="Ссылка на изображение (необязательно):",
        placeholder="https://example.com/banner.png",
        required=False
    )

    async def on_submit(self, interaction: Interaction):
        error = utils.check_on_errors(self.name.value, self.description.value, date=self.time.value, image_url=self.image.value)
        if error:
            await interaction.response.edit_message(view=views.ErrorView(text="Ошибка. Проверьте, подходит ли заполненная вами информация под условия:\n> Поля \"Название\" и \"Описание\" не должны содержать ссылок\n> В поле \"Время проедения ивента\" должна быть указана еще не прошедшая дата в формате дд.мм.гггг чч:мм (напр.: 01.01.2030 08:30)\n> В поле \"Ссылка на изображение\" должна быть корректная http(s)-ссылка или поле должно быть пустым"))
        else:
            await utils.modal_submit_handler(interaction=interaction, modal=self, type=1, voice_type=self.voice_type)