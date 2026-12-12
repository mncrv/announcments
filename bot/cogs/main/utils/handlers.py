from discord import EntityType, ui, Interaction, PrivacyLevel
import re

from dotenv import dotenv_values

from .. import utils, views
from ..constants import DEFAULT_EVENT_IMAGE_URI, get_local_image_file, get_local_image_path
from ..modals import CinemaTemplateModal, EventTemplateModal, TimeModal

config = dotenv_values("./bot/.env")


async def select_handler(interaction: Interaction, select: ui.Select):
    selected = select.values[0]
    match selected:
        case "event":
            await interaction.response.edit_message(view=views.SecondStep())
        case "cinema":
            await interaction.response.send_modal(CinemaTemplateModal())
        case "own_template":
            await interaction.response.edit_message(view=views.VoiceTypeSelect())
        case "tribune":
            await interaction.response.send_modal(
                EventTemplateModal(voice_type=selected)
            )
        case "voice_chat":
            await interaction.response.send_modal(
                EventTemplateModal(voice_type=selected)
            )
        case _:
            template = utils.get_templates_list()["AnnouncmentViews"][selected]
            await interaction.response.send_modal(TimeModal(template=template))


async def modal_submit_handler(
    interaction: Interaction,
    modal: ui.Modal,
    type: int,
    voice_type: str = "voice_chat",
    is_template: bool = False,
    template: dict | None = None,
):
    message_id = interaction.message.id

    # Сразу отвечаем на запрос дабы избежать ошибки 404
    await interaction.response.defer()

    channel_id = (
        (
            config["EVENT_VOICE_ID"]
            if voice_type == "voice_chat"
            else config["EVENT_TRIBUNE_ID"]
        )
        if type == 1
        else config["CINEMA_TRIBUNE_ID"]
    )
    channel = interaction.guild.get_channel(int(channel_id))
    senior_staff_channel = interaction.guild.get_channel(
        int(config["SENIOR_STAFF_CHAT_ID"])
    )

    is_day = utils.is_time_in_range(4, 16)
    template_image_url = template.get("image", "") if is_template else ""
    image_input = getattr(modal, "image", None)
    custom_image_url = (
        image_input.value.strip() if image_input and image_input.value else ""
    )
    image_url = template_image_url or custom_image_url or DEFAULT_EVENT_IMAGE_URI
    local_image_path = get_local_image_path(image_url)
    image = (
        local_image_path.read_bytes()
        if local_image_path
        else await utils.dowload_image_bytes(image_url=image_url)
    )

    # Создание события
    event = await interaction.guild.create_scheduled_event(
        name=template["Container"]["game_name"] if is_template else modal.name.value,
        start_time=utils.date_to_timestamp(date_str=modal.time.value)[1],
        channel=channel,
        description=template["Container"]["desc"]
        if is_template
        else modal.description.value,
        image=image,
        privacy_level=PrivacyLevel.guild_only,
        entity_type=EntityType.voice
        if voice_type == "voice_chat" and type == 1
        else EntityType.stage_instance,
    )

    match type:
        case 1:
            event_preview = views.AnnouncmentPreview(
                image_url=image_url,
                main_text=f"# {config['UTIL_DAY_THEME_FLOWER' if is_day else 'UTIL_NIGHT_THEME_FLOWER']}{template['Container']['name']}\n{template['Container']['desc']}\n> Место проведения: <#{config['EVENT_VOICE_ID'] if voice_type == 'voice_chat' else config['EVENT_TRIBUNE_ID']}>\n> Ивентмод: <@{interaction.user.id}>"
                if is_template
                else f"# {config['UTIL_DAY_THEME_FLOWER' if is_day else 'UTIL_NIGHT_THEME_FLOWER']}・**Ждём всех на игру {modal.name.value}**\n{modal.description.value}\n> Место проведения: <#{config['EVENT_VOICE_ID'] if voice_type == 'voice_chat' else config['EVENT_TRIBUNE_ID']}>\n> Ивентмод: <@{interaction.user.id}>",
                secondary_text=f"""{config["UTIL_DAY_CLOCK_TOP" if is_day else "UTIL_NIGHT_CLOCK_TOP"]}ㅤ**Время проведения:**\n{config["UTIL_DAY_CLOCK_BOTTOM" if is_day else "UTIL_NIGHT_CLOCK_BOTTOM"]}ㅤ<t:{utils.date_to_timestamp(date_str=modal.time.value)[0]}:f> [Уведомить меня](https://discord.gg/heavenlyy?event={event.id})\n{config["UTIL_DAY_FISH_TOP" if is_day else "UTIL_NIGHT_FISH_TOP"]}ㅤ**Награды за участие:**\n{config["UTIL_DAY_FISH_BOTTOM" if is_day else "UTIL_NIGHT_FISH_BOTTOM"]}ㅤ5 кейсов **"Пиршество в честь торжества"** (<:utilpirshestvo:1528813802324496444>)""",
                event_id=event.id,
                event_type=type,
                do_return=True if is_template else False,
                start_time=utils.date_to_timestamp(date_str=modal.time.value)[0],
            )
            local_image_file = get_local_image_file(image_url)
            if is_template:
                edit_kwargs = (
                    {"attachments": [local_image_file]} if local_image_file else {}
                )
                await interaction.followup.edit_message(
                    message_id=message_id, view=event_preview, **edit_kwargs
                )
            else:
                send_kwargs = (
                    {"file": local_image_file} if local_image_file else {}
                )
                await senior_staff_channel.send(view=event_preview, **send_kwargs)
                await interaction.followup.edit_message(
                    message_id=message_id,
                    view=views.FinishedView(
                        text="Заполненный шаблон отправлен высшей модерации на рассмотрение."
                    ),
                    attachments=[],
                )
        case 2:
            cinema_preview = views.AnnouncmentPreview(
                image_url=image_url,
                main_text=f"# {config['UTIL_DAY_THEME_FLOWER' if is_day else 'UTIL_NIGHT_THEME_FLOWER']}・**{modal.name.value}**\n{modal.description.value}\n> Место проведения: <#{config['CINEMA_TRIBUNE_ID']}>\n> Ивентмод: <@{interaction.user.id}>",
                secondary_text=f"""{config["UTIL_DAY_CLOCK_TOP" if is_day else "UTIL_NIGHT_CLOCK_TOP"]}ㅤ**Время проведения:**\n{config["UTIL_DAY_CLOCK_BOTTOM" if is_day else "UTIL_NIGHT_CLOCK_BOTTOM"]}ㅤ<t:{utils.date_to_timestamp(date_str=modal.time.value)[0]}:f> [Уведомить меня](https://discord.gg/heavenlyy?event={event.id})\n{config["UTIL_DAY_FISH_TOP" if is_day else "UTIL_NIGHT_FISH_TOP"]}ㅤ**Награды за участие:**\n{config["UTIL_DAY_FISH_BOTTOM" if is_day else "UTIL_NIGHT_FISH_BOTTOM"]}ㅤ5 кейсов **"Пиршество в честь торжества"** (<:utilpirshestvo:1528813802324496444>)""",
                event_id=event.id,
                event_type=type,
                do_return=False,
                start_time=utils.date_to_timestamp(date_str=modal.time.value)[0],
            )
            local_image_file = get_local_image_file(image_url)
            send_kwargs = (
                {"file": local_image_file} if local_image_file else {}
            )
            await senior_staff_channel.send(view=cinema_preview, **send_kwargs)
            await interaction.followup.edit_message(
                message_id=message_id,
                view=views.FinishedView(
                    text="Заполненный шаблон отправлен высшей модерации на рассмотрение."
                ),
                attachments=[],
            )
