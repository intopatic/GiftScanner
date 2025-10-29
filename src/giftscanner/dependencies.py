from dishka import Provider, Scope, provide

from giftscanner.settings import BotSettings, TelegramSessionSettings


class AppProvider(Provider):
	@provide(scope=Scope.APP)
	def get_bot_settings(self) -> BotSettings:
		return BotSettings() # pyright: ignore

	@provide(scope=Scope.APP)
	def get_telegram_session_settings(self) -> TelegramSessionSettings:
		return TelegramSessionSettings() # pyright: ignore
