from prisma.models import ProfileScanInfo
from pyrogram.client import Client

from giftscanner.repositories import ProfileScanInfoRepository, CreateProfileScanInfo
from giftscanner.services import ExchangeRatesService


class ProfileScanService:
	def __init__(
		self,
		repository: ProfileScanInfoRepository,
		exchange_rates_service: ExchangeRatesService
	):
		self.repository = repository
		self.exchange_rates_service = exchange_rates_service

	async def scan(
		self,
		client: Client,
		user_id: int,
		price_limit: int,
		chat_scan_id: int | None = None,
	) -> ProfileScanInfo:
		user = await client.get_users(user_id)
		
		if isinstance(user, list):
			raise ValueError

		gifts_count = await client.get_chat_gifts_count(user_id)
		total_price = 0

		if not gifts_count == 0:
			gifts = client.get_chat_gifts(
				user_id, exclude_unlimited=True, sort_by_price=True
			)

			async for gift in gifts:
				if gift.is_limited and gift.value_amount and gift.value_currency:
					total_price += round(float(self.exchange_rates_service.convert_to_usd(gift.value_amount//100, gift.value_currency).amount))

		return await self.repository.create(CreateProfileScanInfo(
			session_phone_number=client.name,
			user_id=user.id,
			user_fullname=user.full_name,
			user_username=user.username,
			total_price=total_price,
			chat_scan_id=chat_scan_id,
			limit_satisfied=total_price >= price_limit
		))
