from discord import ui, Interaction

from .. import utils, views

class TimeModal(ui.Modal, title="Выберите время для события"):
    def __init__(self, template: dict):
        super().__init__()

        self.template = template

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
        error = utils.check_on_errors("", date=self.time.value, image_url=self.image.value)
        if error:
            await interaction.response.edit_message(view=views.ErrorView(text="Ошибка. Проверьте, подходит ли заполненная вами информация под условия:\n> В поле \"Время проедения ивента\" должна быть указана еще не прошедшая дата в формате дд.мм.гггг чч:мм (напр.: 01.01.2030 08:30)\n> В поле \"Ссылка на изображение\" должна быть корректная http(s)-ссылка или поле должно быть пустым"))
        else:
            await utils.modal_submit_handler(interaction=interaction, modal=self, type=1, is_template=True, template=self.template)