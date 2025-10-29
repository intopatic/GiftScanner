from prisma.models import ChatScanInfo
from pyrogram.client import Client

from giftscanner.repositories import ChatScanInfoRepository, CreateChatScanInfo, UpdateChatScanInfo
from giftscanner.services import ProfileScanService


class ChatScanService:
	def __init__(
		self,
		repository: ChatScanInfoRepository,
		profile_scan_service: ProfileScanService
	):
		self.repository = repository
		self.profile_scan_service = profile_scan_service

	async def get_all(self) -> list[ChatScanInfo]:
		return await self.repository.get_all()

	async def scan(self, client: Client, chat_id: int, members_limit: int = 0, gifts_limit: int = 0) -> ChatScanInfo:
		chat = await client.get_chat(chat_id)
		chat_scan = await self.repository.create(CreateChatScanInfo(
			session_phone_number=client.name,
			chat_id=chat_id,
			chat_title=chat.title,
			chat_username=chat.username
		))

		profile_scans = []

		async for member in chat.get_members(limit=members_limit):
			profile_scans.append(await self.profile_scan_service.scan(client, member.user.id, gifts_limit, chat_scan.id))

		await self.repository.update(UpdateChatScanInfo(
			id=chat_scan.id,
			ended_at=datetime.now(),
			is_ended=True
		))

		chat_scan = await self.repository.get(chat_id)
		if chat_scan:
			return chat_scan
		raise
