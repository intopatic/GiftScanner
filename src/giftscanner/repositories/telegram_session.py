from dataclasses import dataclass

from prisma import Prisma
from prisma.models import TelegramSession
from prisma.types import TelegramSessionUpdateInput


@dataclass
class CreateTelegramSession:
	phone_number: str
	api_id: int
	api_hash: str
	path: str


@dataclass
class UpdateTelegramSession:
	phone_number: str
	path: str | None = None


class TelegramSessionRepository:
	def __init__(self, prisma: Prisma):
		self.prisma = prisma

	async def create(self, dto: CreateTelegramSession) -> TelegramSession:
		return await self.prisma.telegramsession.create(
			data={
				"phone_number": dto.phone_number,
				"api_id": dto.api_id,
				"api_hash": dto.api_hash,
				"path": dto.path
			}
		)

	async def get(self, phone_number: str) -> TelegramSession | None:
		return await self.prisma.telegramsession.find_first(
			where={"phone_number": phone_number}
		)

	async def get_all(self) -> list[TelegramSession]:
		return await self.prisma.telegramsession.find_many()

	async def update(self, dto: UpdateTelegramSession) -> None:
		data: TelegramSessionUpdateInput = {}
		if dto.path is not None:
			data["path"] = dto.path
		await self.prisma.telegramsession.update(
			where={"phone_number": dto.phone_number}, data=data
		)
