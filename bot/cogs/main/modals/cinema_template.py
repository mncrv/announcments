from discord import ui, TextStyle, Interaction

from .. import utils, views

class CinemaTemplateModal(ui.Modal, title="Заполните шаблон"):
    image = ui.TextInput(
        label="Ссылка на баннер:",
        placeholder="Введите ссылку в формате URL..."
    )
    name = ui.TextInput(
        label="Название фильма:",
        placeholder="Введите название...",
        style=TextStyle.paragraph
    )
    description = ui.TextInput(
        label="Описание фильма:",
        placeholder="Введите описание...",
        style=TextStyle.paragraph
    )
    time = ui.TextInput(
        label="Время проведения ивента (по МСК, UTC+3):",
        placeholder="10.01.2026 12:30"
    )

    async def on_submit(self, interaction: Interaction):
        error = utils.check_on_errors(self.name.value, self.description.value, date=self.time.value)
        if error:
            await interaction.response.edit_message(view=views.ErrorView(text="Ошибка. Проверьте, подходит ли заполненная вами информация под условия:\n> Поля \"Название\" и \"Описание\" не должны содержать ссылок\n> В поле \"Время проедения ивента\" должна быть указана еще не прошедшая дата в формате дд.мм.гггг чч:мм (напр.: 01.01.2030 08:30)"))
        else:
            await utils.modal_submit_handler(interaction=interaction, modal=self, type=2)