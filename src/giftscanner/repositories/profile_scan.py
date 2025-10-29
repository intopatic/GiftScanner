from dataclasses import dataclass
from prisma import Prisma
from prisma.models import ProfileScanInfo
from prisma.types import ProfileScanInfoUpdateInput


@dataclass
class CreateProfileScanInfo:
	session_phone_number: str
	user_id: int
	user_fullname: str
	user_username: str | None = None
	chat_scan_id: int | None = None
	limit_satisfied: bool = False
	total_price: int = 0


@dataclass
class UpdateProfileScanInfo:
	id: int
	total_price: int | None = None
	limit_satisfied: bool | None = None


class ProfileScanInfoRepository:
	def __init__(self, prisma: Prisma):
		self.prisma = prisma

	async def create(self, dto: CreateProfileScanInfo) -> ProfileScanInfo:
		return await self.prisma.profilescaninfo.create(
			data={
				"session_phone_number": dto.session_phone_number,
				"user_id": dto.user_id,
				"user_fullname": dto.user_fullname,
				"user_username": dto.user_username,
				"chat_scan_id": dto.chat_scan_id,
				"limit_satisfied": dto.limit_satisfied,
				"total_price": dto.total_price
			}
		)

	async def get(self, id: int) -> ProfileScanInfo | None:
		return await self.prisma.profilescaninfo.find_first(
			where={"id": id}
		)

	async def update(self, dto: UpdateProfileScanInfo) -> None:
		data: ProfileScanInfoUpdateInput = {}
		if dto.total_price is not None:
			data["total_price"] = dto.total_price
		if dto.limit_satisfied is not None:
			data["limit_satisfied"] = dto.limit_satisfied
		await self.prisma.profilescaninfo.update(
			where={"id": dto.id}, data=data
		)
