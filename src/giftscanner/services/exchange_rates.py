from datetime import datetime
from typing import Any

from currencyapinet import Currency
from dinero import Dinero, currencies

from giftscanner.entities import ExchangeRates
from giftscanner.repositories import ExchangeRatesRepository
from giftscanner.utils import get_dinero_currency


class ExchangeRatesService:
	def __init__(self, repository: ExchangeRatesRepository, exchange_api: Currency):
		self.repository = repository
		self.exchange_api = exchange_api

	def get(self) -> ExchangeRates:
		self.check_update()
		return self.repository.get()

	def convert_to_usd(self, amount: float, code: str) -> Dinero:
		self.check_update()
		currency = get_dinero_currency(code)
		exchange_rates = self.get()
		if currency is None:
			raise ValueError
		rate = exchange_rates.get_rate(code)
		if rate is None:
			raise ValueError
		return Dinero(amount, currency).convert(float(rate.amount), currencies.USD)

	def update(self) -> ExchangeRates:
		exchange_response = self.exchange_api.rates().get()
		if not isinstance(exchange_response, dict):
			raise ValueError
		rates = []
		for raw_rate in exchange_response["rates"]:
			currency = getattr(currencies, raw_rate[0].upper(), None)
			if currency is not None:
				rates.append(Dinero(raw_rate[1], raw_rate[0]))
		return self.repository.update(rates)

	def check_update(self) -> None:
		if (self.get().updated_at - datetime.now()).days > 0:
			self.update()
