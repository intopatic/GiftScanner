from dataclasses import dataclass
from datetime import datetime
from typing import Any

from dinero import Dinero, currencies


@dataclass
class ExchangeRates:
	rates: list[Dinero]
	updated_at: datetime

	def get_rate(self, code: str) -> Dinero | None:
		for rate in self.rates:
			if rate.code == code.upper():
				return rate
		else:
			return None
