"""Schemas Pydantic para validação de dados."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class TokenResponse(BaseModel):
    """Schema para resposta de token JWT."""

    access_token: str = Field(..., description="Token JWT de acesso")
    token_type: str = Field(default="bearer", description="Tipo do token")
    expires_in: int = Field(..., description="Tempo de expiração em segundos")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "expires_in": 1800,
            }
        }
    )


class ErrorResponse(BaseModel):
    """Schema para resposta de erro."""

    error: str = Field(..., description="Mensagem de erro")
    detail: Optional[str] = Field(None, description="Detalhes adicionais do erro")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "error": "Recurso não encontrado",
                "detail": "O recurso solicitado não existe",
            }
        }
    )


class HealthResponse(BaseModel):
    """Schema para resposta do health check."""

    status: str = Field(default="healthy", description="Status da aplicação")
    version: str = Field(..., description="Versão da aplicação")
    timestamp: datetime = Field(..., description="Timestamp da verificação")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": "healthy",
                "version": "0.1.0",
                "timestamp": "2024-03-22T10:30:00Z",
            }
        }
    )
