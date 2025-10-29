from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.kbd import Start
from aiogram_dialog.widgets.text import Const

from giftscanner.bot.states import (
	ChatScanSG,
	MenuSG,
	ProfileScanMenuSG,
	TelegramSessionMenuSG
)


menu_dialog = Dialog(
	Window(
		Const("Меню"),
		Start(
			Const("Сессии"),
			id="start_telegram_session_menu",
			state=TelegramSessionMenuSG.main
		),
		Start(
			Const("Сканирование чатов"),
			id="start_chat_scan_menu",
			state=ChatScanSG.main
		),
		Start(
			Const("Сканирование профилей"),
			id="start_profile_scan_menu",
			state=ProfileScanMenuSG.main
		),
		state=MenuSG.main
	)
)
