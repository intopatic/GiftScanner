from dinero import currencies
from dinero.types import Currency


def get_dinero_currency(code: str) -> Currency | None:
	return getattr(currencies, code.upper(), None)
