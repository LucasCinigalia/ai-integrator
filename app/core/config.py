"""Configurações da aplicação usando Pydantic Settings."""

import logging
from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """
    Configurações da aplicação carregadas de variáveis de ambiente.

    Usa Pydantic Settings para validação e carregamento automático do .env.
    """

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )

    api_base_url: str = Field(
        default="https://api.tallos.com.br/v2",
        description="URL base da API RD Station Conversas (Tallos)",
    )
    api_timeout: int = Field(default=30, description="Timeout para requisições HTTP em segundos")
    api_token: Optional[str] = Field(
        default=None, description="Token JWT pré-configurado da API externa"
    )

    jwt_secret: str = Field(
        default="dev-secret-key-change-in-production",
        description="Chave secreta para assinar tokens JWT",
    )
    jwt_algorithm: str = Field(default="HS256", description="Algoritmo de criptografia JWT")
    token_expiry_minutes: int = Field(
        default=30, description="Tempo de expiração do token em minutos"
    )

    app_name: str = Field(default="API Integrator", description="Nome da aplicação")
    app_version: str = Field(default="0.1.0", description="Versão da aplicação")
    debug: bool = Field(default=False, description="Modo debug")

    host: str = Field(default="0.0.0.0", description="Host do servidor")
    port: int = Field(default=8000, description="Porta do servidor")

    http_ssl_verify: bool = Field(
        default=True,
        description="Validar certificados TLS nas requisições httpx (desative só em dev)",
    )
    http_ssl_ca_bundle: Optional[str] = Field(
        default=None,
        description="Caminho para arquivo PEM com CAs extras (ex.: CA corporativa / proxy SSL)",
    )

    rd_conversas_customer_id: Optional[str] = Field(
        default="69d9498130b481650225f6c8",
        description="Customer ID fixo para RD Conversas (provisório enquanto extração do JWT não está correta)",
    )

    rd_conversas_private_key_path: Optional[str] = Field(
        default="secrets/rd_conversas_private.jwk.json",
        description="Caminho para arquivo JWK com chave privada RSA para descriptografia (opcional)",
    )

    @field_validator("http_ssl_ca_bundle", mode="before")
    @classmethod
    def strip_empty_ca_bundle(cls, v: Optional[str]) -> Optional[str]:
        """Normaliza string vazia para None."""
        if v is None or (isinstance(v, str) and not v.strip()):
            return None
        return v

    @property
    def http_verify(self) -> bool | str:
        """
        Valor do parâmetro ``verify`` do httpx.

        Prioridade: bundle PEM existente > http_ssl_verify (False desabilita verificação).
        """
        if self.http_ssl_ca_bundle:
            bundle_path = Path(self.http_ssl_ca_bundle)
            if bundle_path.is_file():
                return str(bundle_path.resolve())
            logger.warning(
                "HTTP_SSL_CA_BUNDLE não encontrado ou não é arquivo: %s. "
                "Usando http_ssl_verify=%s.",
                bundle_path,
                self.http_ssl_verify,
            )
        if not self.http_ssl_verify:
            logger.warning(
                "Verificação TLS desativada (HTTP_SSL_VERIFY=false). Não use em produção."
            )
            return False
        return True

    @property
    def rd_conversas_private_key_jwk(self) -> Optional[str]:
        """Carrega chave privada JWK do arquivo."""
        if not self.rd_conversas_private_key_path:
            return None

        key_path = Path(self.rd_conversas_private_key_path)
        if not key_path.exists():
            logger.warning("Arquivo de chave privada não encontrado: %s", key_path)
            return None

        try:
            return key_path.read_text(encoding="utf-8")
        except Exception as e:
            logger.error("Erro ao ler chave privada: %s", e)
            return None


@lru_cache
def get_settings() -> Settings:
    """
    Retorna instância singleton das configurações.

    Usa lru_cache para garantir que apenas uma instância seja criada
    durante o ciclo de vida da aplicação.

    Returns:
        Settings: Instância das configurações
    """
    return Settings()


settings = get_settings()
