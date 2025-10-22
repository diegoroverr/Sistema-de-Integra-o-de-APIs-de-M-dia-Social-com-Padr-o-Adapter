
from social_media_manager import IGerenciadorMidiaSocial, Conteudo, Publicacao, Estatisticas
from tiktok_mock_api import TikTokMockAPI
from datetime import datetime
from typing import Dict, Any, List

class TikTokAdapter(IGerenciadorMidiaSocial):
    def __init__(self, api: TikTokMockAPI):
        self._api = api
        self._platform_name = "TikTok"
        self._user_id = "mock_tiktok_user" # Assuming a default user for the mock API

    def autenticar(self, credenciais: Dict[str, Any]) -> bool:
        api_key = credenciais.get("api_key")
        secret_key = credenciais.get("secret_key")
        return self._api.authenticate(api_key, secret_key)

    def publicar_conteudo(self, conteudo: Conteudo) -> Publicacao:
        video_data = self._api.upload_video(self._user_id, conteudo.texto, conteudo.midia_url, conteudo.texto) # Using text for title and description for simplicity
        return self._adapt_tiktok_video_to_publicacao(video_data)

    def obter_publicacoes_recentes(self, limite: int = 10) -> List[Publicacao]:
        user_videos = self._api.get_user_videos(self._user_id, limite)
        return [self._adapt_tiktok_video_to_publicacao(video) for video in user_videos]

    def obter_estatisticas_publicacao(self, publicacao_id: str) -> Estatisticas:
        insights = self._api.get_video_insights(publicacao_id)
        return Estatisticas(
            curtidas=insights.get("likes", 0),
            comentarios=insights.get("comments", 0),
            compartilhamentos=insights.get("shares", 0),
            visualizacoes=insights.get("views", 0)
        )

    def agendar_publicacao(self, conteudo: Conteudo, data_agendamento: datetime) -> Publicacao:
        scheduled_video_data = self._api.schedule_video_upload(self._user_id, conteudo.texto, conteudo.midia_url, data_agendamento, conteudo.texto)
        return self._adapt_tiktok_video_to_publicacao(scheduled_video_data)

    def obter_nome_plataforma(self) -> str:
        return self._platform_name

    def _adapt_tiktok_video_to_publicacao(self, video_data: Dict[str, Any]) -> Publicacao:
        conteudo = Conteudo(
            id=video_data["id"],
            texto=video_data["description"],
            midia_url=video_data.get("video_url"),
            data_criacao=datetime.fromisoformat(video_data["created_time"])
        )
        return Publicacao(
            id=video_data["id"],
            conteudo=conteudo,
            plataforma=self._platform_name,
            data_publicacao=datetime.fromisoformat(video_data["created_time"]),
            url=f"https://www.tiktok.com/@{self._user_id}/video/{video_data["id"]}", # Mock URL
            estatisticas={
                "likes": video_data.get("likes_count", 0),
                "comments": video_data.get("comments_count", 0),
                "shares": video_data.get("shares_count", 0),
                "views": video_data.get("views_count", 0)
            }
        )

