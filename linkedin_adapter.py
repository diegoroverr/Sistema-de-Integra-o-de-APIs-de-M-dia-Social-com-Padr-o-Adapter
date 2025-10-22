
from social_media_manager import IGerenciadorMidiaSocial, Conteudo, Publicacao, Estatisticas
from linkedin_mock_api import LinkedInMockAPI
from datetime import datetime
from typing import Dict, Any, List

class LinkedInAdapter(IGerenciadorMidiaSocial):
    def __init__(self, api: LinkedInMockAPI):
        self._api = api
        self._platform_name = "LinkedIn"
        self._user_id = "mock_linkedin_user" # Assuming a default user for the mock API

    def autenticar(self, credenciais: Dict[str, Any]) -> bool:
        client_id = credenciais.get("client_id")
        client_secret = credenciais.get("client_secret")
        return self._api.authenticate(client_id, client_secret)

    def publicar_conteudo(self, conteudo: Conteudo) -> Publicacao:
        post_data = self._api.share_post(self._user_id, conteudo.texto, conteudo.midia_url)
        return self._adapt_linkedin_post_to_publicacao(post_data)

    def obter_publicacoes_recentes(self, limite: int = 10) -> List[Publicacao]:
        user_posts = self._api.get_user_posts(self._user_id, limite)
        return [self._adapt_linkedin_post_to_publicacao(post) for post in user_posts]

    def obter_estatisticas_publicacao(self, publicacao_id: str) -> Estatisticas:
        analytics = self._api.get_post_analytics(publicacao_id)
        return Estatisticas(
            curtidas=analytics.get("likes_count", 0),
            comentarios=analytics.get("comments_count", 0),
            compartilhamentos=analytics.get("shares_count", 0),
            visualizacoes=analytics.get("views", 0)
        )

    def agendar_publicacao(self, conteudo: Conteudo, data_agendamento: datetime) -> Publicacao:
        scheduled_post_data = self._api.schedule_share(self._user_id, conteudo.texto, data_agendamento, conteudo.midia_url)
        return self._adapt_linkedin_post_to_publicacao(scheduled_post_data)

    def obter_nome_plataforma(self) -> str:
        return self._platform_name

    def _adapt_linkedin_post_to_publicacao(self, post_data: Dict[str, Any]) -> Publicacao:
        conteudo = Conteudo(
            id=post_data["id"],
            texto=post_data["text"],
            midia_url=post_data.get("content_url"),
            data_criacao=datetime.fromisoformat(post_data["created_at"])
        )
        return Publicacao(
            id=post_data["id"],
            conteudo=conteudo,
            plataforma=self._platform_name,
            data_publicacao=datetime.fromisoformat(post_data["created_at"]),
            url=f"https://www.linkedin.com/feed/update/{post_data["id"]}/", # Mock URL
            estatisticas={
                "likes": post_data.get("likes", 0),
                "comments": post_data.get("comments", 0),
                "shares": post_data.get("shares", 0)
            }
        )

