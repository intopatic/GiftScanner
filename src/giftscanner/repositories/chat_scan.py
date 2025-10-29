from dataclasses import dataclass
from datetime import datetime

from prisma import Prisma
from prisma.models import ChatScanInfo
from prisma.types import ChatScanInfoUpdateInput


@dataclass
class CreateChatScanInfo:
	session_phone_number: str
	chat_id: int
	chat_title: str
	chat_username: str | None = None


@dataclass
class UpdateChatScanInfo:
	id: int
	ended_at: datetime
	is_ended: bool = False


class ChatScanInfoRepository:
	def __init__(self, prisma: Prisma):
		self.prisma = prisma

	async def create(self, dto: CreateChatScanInfo) -> ChatScanInfo:
		return await self.prisma.chatscaninfo.create(
			data={
				"session_phone_number": dto.session_phone_number,
				"chat_id": dto.chat_id,
				"chat_title": dto.chat_title,
				"chat_username": dto.chat_username
			}
		)

	async def get(self, id: int) -> ChatScanInfo | None:
		return await self.prisma.chatscaninfo.find_first(
			where={"id": id}
		)

	async def get_all(self) -> list[ChatScanInfo]:
		return await self.prisma.chatscaninfo.find_many()

	async def update(self, dto: UpdateChatScanInfo) -> None:
		data: ChatScanInfoUpdateInput = {}
		if dto.ended_at is not None:
			data["ended_at"] = dto.ended_at
		if dto.is_ended is not None:
			data["is_ended"] = dto.is_ended
		await self.prisma.chatscaninfo.update(
			where={"id": dto.id}, data=data
		)
