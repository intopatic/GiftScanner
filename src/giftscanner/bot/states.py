from aiogram.fsm.state import StatesGroup, State


class MenuSG(StatesGroup):
	main = State()


class ChatScanMenuSG(StatesGroup):
	main = State()
	selected = State()


class ProfileScanMenuSG(StatesGroup):
	main = State()
	selected = State()


class TelegramSessionMenuSG(StatesGroup):
	main = State()
	selected = State()


class TelegramSessionUploadSG(StatesGroup):
	input_phone_number = State()
	input_api_id = State()
	input_api_hash = State()
	input_sent_code = State()
	input_password = State()
	result = State()


class ChatScanSG(StatesGroup):
	main = State()
	input_chat_id = State()
	input_gifts_limit = State()
	input_min_price = State()
	select_session = State()
	processing = State()
	result = State()


class ProfileScanSG(StatesGroup):
	main = State()
	input_user_id = State()
	input_gifts_limit = State()
	input_min_price = State()
	select_session = State()
	processing = State()
	result = State()
