from pydantic_settings import BaseSettings, SettingsConfigDict


ENV_FILE = ".env"


class EnvSettings(BaseSettings):
	model_config = SettingsConfigDict(
		env_file=ENV_FILE, env_file_encoding="utf-8", extra="ignore"
	)


class BotSettings(EnvSettings):
	model_config = SettingsConfigDict(env_prefix="BOT_")

	token: str


class ExchangeAPISettings(EnvSettings):
	model_config = SettingsConfigDict(env_prefix="EXCHANGE_API_")

	token: str


class TelegramSessionSettings(EnvSettings):
	model_config = SettingsConfigDict(env_prefix="SESSION_")

	device_model: str
	workdir: str
