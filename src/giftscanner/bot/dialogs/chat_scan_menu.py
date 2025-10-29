from typing import Any

from aiogram.types import CallbackQuery
from aiogram_dialog import Dialog, DialogManager, Window
from aiogram_dialog.widgets.kbd import ScrollingGroup, Select
from aiogram_dialog.widgets.text import Format, List
from dishka import FromDishka
from dishka.integrations.aiogram_dialog import inject

from giftscanner.bot.states import ChatScanMenuSG
from giftscanner.services.chat_scan import ChatScanService


@inject
async def main_getter(
	dialog_manager: DialogManager,
	chat_scan_service: FromDishka[ChatScanService],
	*args,
	**kwargs
) -> dict[str, Any]:
	return {
		"chat_scans": await chat_scan_service.get_all(),
	}


@inject
async def selected_getter(
	dialog_manager: DialogManager,
	chat_scan_service: FromDishka[ChatScanService],
	*args,
	**kwargs
) -> dict[str, Any]:
	return {}


async def on_chat_scan_select(
	callback: CallbackQuery,
	widget: Select,
	dialog_manager: DialogManager,
	item_id: int
) -> None:
	dialog_manager.dialog_data[""]
	await dialog_manager.switch_to(ChatScanMenuSG.selected)


chat_scan_menu = Dialog(
	Window(
		List(
			Format("ID {item.id} | {}$"),
			items="chat_scans",
		),
		ScrollingGroup(
			Select(
				Format("ID {item.id} | {item.date.}"),
				id="chat_scan_select",
				item_id_getter=lambda item: item.id,
				items="chat_scans"
			),
			id=
		),
		state=ChatScanMenuSG.main
	),
	Window(
		Format("Скан чата #{chat_scan.id}\n"),
		Format("Чат: {}"),
		state=ChatScanMenuSG.selected
	)
)
