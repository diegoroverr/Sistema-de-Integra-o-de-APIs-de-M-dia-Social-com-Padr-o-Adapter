
from social_media_manager import IGerenciadorMidiaSocial, Conteudo, Publicacao, Estatisticas
from instagram_mock_api import InstagramMockAPI
from datetime import datetime
from typing import Dict, Any, List

class InstagramAdapter(IGerenciadorMidiaSocial):
    def __init__(self, api: InstagramMockAPI):
        self._api = api
        self._platform_name = "Instagram"
        self._user_id = "mock_insta_user" # Assuming a default user for the mock API

    def autenticar(self, credenciais: Dict[str, Any]) -> bool:
        access_token = credenciais.get("access_token")
        return self._api.authenticate(access_token)

    def publicar_conteudo(self, conteudo: Conteudo) -> Publicacao:
        post_data = self._api.upload_media(self._user_id, conteudo.texto, conteudo.midia_url)
        return self._adapt_instagram_post_to_publicacao(post_data)

    def obter_publicacoes_recentes(self, limite: int = 10) -> List[Publicacao]:
        user_media = self._api.get_user_media(self._user_id, limite)
        return [self._adapt_instagram_post_to_publicacao(media) for media in user_media]

    def obter_estatisticas_publicacao(self, publicacao_id: str) -> Estatisticas:
        insights = self._api.get_media_insights(publicacao_id)
        return Estatisticas(
            curtidas=insights.get("likes_count", 0),
            comentarios=insights.get("comments_count", 0),
            visualizacoes=insights.get("reach", 0) # Mapping reach to views for simplicity
        )

    def agendar_publicacao(self, conteudo: Conteudo, data_agendamento: datetime) -> Publicacao:
        scheduled_post_data = self._api.schedule_media_upload(self._user_id, conteudo.texto, conteudo.midia_url, data_agendamento)
        return self._adapt_instagram_post_to_publicacao(scheduled_post_data)

    def obter_nome_plataforma(self) -> str:
        return self._platform_name

    def _adapt_instagram_post_to_publicacao(self, post_data: Dict[str, Any]) -> Publicacao:
        conteudo = Conteudo(
            id=post_data["id"],
            texto=post_data["caption"],
            midia_url=post_data.get("media_url"),
            data_criacao=datetime.fromisoformat(post_data["timestamp"])
        )
        return Publicacao(
            id=post_data["id"],
            conteudo=conteudo,
            plataforma=self._platform_name,
            data_publicacao=datetime.fromisoformat(post_data["timestamp"]),
            url=f"https://www.instagram.com/p/{post_data["id"]}/", # Mock URL
            estatisticas={
                "likes": post_data.get("likes", 0),
                "comments": post_data.get("comments", 0)
            }
        )

