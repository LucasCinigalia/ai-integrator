"""Dependências FastAPI para injeção de dependência."""

from app.clients.rd_conversas_client import RDConversasClient
from app.services.rd_conversas_service import RDConversasService


def get_rd_conversas_service() -> RDConversasService:
    """
    Retorna instância do RDConversasService.

    Returns:
        RDConversasService: Instância do serviço RD Conversas
    """
    client = RDConversasClient()
    return RDConversasService(client)
