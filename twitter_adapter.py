
from social_media_manager import IGerenciadorMidiaSocial, Conteudo, Publicacao, Estatisticas
from twitter_mock_api import TwitterMockAPI
from datetime import datetime
from typing import Dict, Any, List

class TwitterAdapter(IGerenciadorMidiaSocial):
    def __init__(self, api: TwitterMockAPI):
        self._api = api
        self._platform_name = "Twitter"
        self._user_id = "mock_user" # Assuming a default user for the mock API

    def autenticar(self, credenciais: Dict[str, Any]) -> bool:
        api_key = credenciais.get("api_key")
        api_secret = credenciais.get("api_secret")
        return self._api.authenticate(api_key, api_secret)

    def publicar_conteudo(self, conteudo: Conteudo) -> Publicacao:
        tweet_data = self._api.post_tweet(self._user_id, conteudo.texto, conteudo.midia_url)
        return self._adapt_tweet_to_publicacao(tweet_data)

    def obter_publicacoes_recentes(self, limite: int = 10) -> List[Publicacao]:
        timeline = self._api.get_user_timeline(self._user_id, limite)
        return [self._adapt_tweet_to_publicacao(tweet) for tweet in timeline]

    def obter_estatisticas_publicacao(self, publicacao_id: str) -> Estatisticas:
        metrics = self._api.get_tweet_metrics(publicacao_id)
        return Estatisticas(
            curtidas=metrics.get("likes", 0),
            comentarios=metrics.get("comments", 0),
            compartilhamentos=metrics.get("retweets", 0)
        )

    def agendar_publicacao(self, conteudo: Conteudo, data_agendamento: datetime) -> Publicacao:
        scheduled_tweet_data = self._api.schedule_tweet(self._user_id, conteudo.texto, data_agendamento, conteudo.midia_url)
        return self._adapt_tweet_to_publicacao(scheduled_tweet_data)

    def obter_nome_plataforma(self) -> str:
        return self._platform_name

    def _adapt_tweet_to_publicacao(self, tweet_data: Dict[str, Any]) -> Publicacao:
        conteudo = Conteudo(
            id=tweet_data["id"],
            texto=tweet_data["text"],
            midia_url=tweet_data.get("media_url"),
            data_criacao=datetime.fromisoformat(tweet_data["created_at"])
        )
        return Publicacao(
            id=tweet_data["id"],
            conteudo=conteudo,
            plataforma=self._platform_name,
            data_publicacao=datetime.fromisoformat(tweet_data["created_at"]),
            url=f"https://twitter.com/{self._user_id}/status/{tweet_data['id']}", # Mock URL
            estatisticas={
                "likes": tweet_data.get("likes", 0),
                "retweets": tweet_data.get("retweets", 0),
                "comments": tweet_data.get("comments", 0)
            }
        )

