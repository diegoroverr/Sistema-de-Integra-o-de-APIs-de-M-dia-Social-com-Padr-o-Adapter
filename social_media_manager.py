
import abc
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any

# Modelos de Dados Unificados
@dataclass
class Conteudo:
    id: str
    texto: str
    midia_url: str = None
    data_criacao: datetime = field(default_factory=datetime.now)
    autor: str = None

@dataclass
class Publicacao:
    id: str
    conteudo: Conteudo
    plataforma: str
    data_publicacao: datetime = field(default_factory=datetime.now)
    url: str = None
    estatisticas: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Estatisticas:
    curtidas: int = 0
    comentarios: int = 0
    compartilhamentos: int = 0
    visualizacoes: int = 0
    engajamento: float = 0.0
    outros: Dict[str, Any] = field(default_factory=dict)

# Interface Unificada para Gerenciamento de Mídias Sociais
class IGerenciadorMidiaSocial(abc.ABC):
    @abc.abstractmethod
    def autenticar(self, credenciais: Dict[str, Any]) -> bool:
        """Autentica na plataforma de mídia social."""
        pass

    @abc.abstractmethod
    def publicar_conteudo(self, conteudo: Conteudo) -> Publicacao:
        """Publica um conteúdo na plataforma."""
        pass

    @abc.abstractmethod
    def obter_publicacoes_recentes(self, limite: int = 10) -> List[Publicacao]:
        """Obtém as publicações mais recentes da plataforma."""
        pass

    @abc.abstractmethod
    def obter_estatisticas_publicacao(self, publicacao_id: str) -> Estatisticas:
        """Obtém estatísticas para uma publicação específica."""
        pass

    @abc.abstractmethod
    def agendar_publicacao(self, conteudo: Conteudo, data_agendamento: datetime) -> Publicacao:
        """Agenda uma publicação para uma data futura."""
        pass

    @abc.abstractmethod
    def obter_nome_plataforma(self) -> str:
        """Retorna o nome da plataforma."""
        pass



