from typing import Awaitable, Callable
from pyrogram.client import Client
from pyrogram.errors import BadRequest, SessionPasswordNeeded
from pyrogram.types import SentCode

from giftscanner.repositories import (
	TelegramSessionRepository,
	CreateTelegramSession,
	UpdateTelegramSession
)


SentCodeGetter = Callable[["TelegramSessionService", SentCode], Awaitable[str]]


class TelegramSessionService:
	def __init__(self, repository: TelegramSessionRepository, **session_parameters):
		self.repository = repository
		self.session_parameters = session_parameters

	async def new_session(
		self,
		api_id: int,
		api_hash: str,
		phone_number: str,
		sent_code_getter: Callable[[Client, SentCode], Awaitable[str]],
		password_getter: Callable[[Client], Awaitable[str]]
	) -> Client:
		client = Client(
			name=phone_number,
			api_id=api_id,
			api_hash=api_hash,
			phone_number=phone_number,
			**self.session_parameters
		)

		is_authorized = await client.connect()
		if is_authorized:
			return client

		sent_code = await client.send_code(phone_number)
		phone_code = await sent_code_getter(client, sent_code)
		
		try:
			await client.sign_in(phone_number, sent_code.phone_code_hash, phone_code)
		except SessionPasswordNeeded as e:
			while True:
				password = await password_getter(client)
				try:
					await client.check_password(password)
					break
				except BadRequest as e:
					pass

		await self.repository.create(CreateTelegramSession(
			phone_number=phone_number,
			api_id=api_id,
			api_hash=api_hash,
			path=str(client.workdir)
		))
		return client

	async def get_session(self, phone_number: str) -> Client:
		return Client(phone_number, **self.session_parameters)

	async def get_all(self) -> list[Client]:
		sessions_info = await self.repository.get_all()
		sessions = []
		for session_info in sessions_info:
			sessions.append(Client(session_info.phone_number, **self.session_parameters))
		return sessions
