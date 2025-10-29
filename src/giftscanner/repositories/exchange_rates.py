import os
import json
from datetime import datetime
from typing import Any

from dinero import Dinero

from giftscanner.entities import ExchangeRates
from giftscanner.utils import get_dinero_currency


class JSONMapper:
	def to_entity(self, json_data: dict[str, Any]) -> ExchangeRates:
		rates = []
		for rate in json_data["rates"]:
			currency = get_dinero_currency(rate["currency"])
			if currency is not None:
				rates.append(Dinero(rate["amount"], currency))
		return ExchangeRates(rates, datetime.strptime(json_data["updated_at"], "%Y.%m.%d"))

	def to_json(self, entity: ExchangeRates) -> dict[str, Any]:
		data = {"rates": [], "updated_at": None}
		for rate in entity.rates:
			data["rates"].append({"currency": rate.currency["code"].upper(), "amount": rate.amount})
		data["updated_at"] = entity.updated_at.strftime("%Y.%m.%d")
		return data


class ExchangeRatesRepository:
	def __init__(self, filepath: str, mapper: JSONMapper):
		self.filepath = filepath
		self.mapper = mapper

	def get(self) -> ExchangeRates:
		if not os.path.exists(self.filepath):
			with open(self.filepath, "w") as file:
				exchange_rates = ExchangeRates([], datetime.now())
				json.dump(self.mapper.to_json(exchange_rates), file)

		with open(self.filepath, "r") as file:
			return self.mapper.to_entity(json.load(file))

	def update(self, currencies: list[Dinero]) -> ExchangeRates:
		with open(self.filepath, "w") as file:
			exchange_rates = ExchangeRates(currencies, datetime.now())
			json.dump(self.mapper.to_json(exchange_rates), file)
		return exchange_rates
