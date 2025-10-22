
from social_media_manager import Conteudo, Publicacao, Estatisticas, IGerenciadorMidiaSocial
from twitter_mock_api import TwitterMockAPI
from twitter_adapter import TwitterAdapter
from instagram_mock_api import InstagramMockAPI
from instagram_adapter import InstagramAdapter
from linkedin_mock_api import LinkedInMockAPI
from linkedin_adapter import LinkedInAdapter
from tiktok_mock_api import TikTokMockAPI
from tiktok_adapter import TikTokAdapter
from datetime import datetime, timedelta
from typing import Dict, Any, List

class GerenciadorMidiaSocial:
    def __init__(self):
        self._adapters: Dict[str, IGerenciadorMidiaSocial] = {}

    def adicionar_plataforma(self, nome_plataforma: str, adapter: IGerenciadorMidiaSocial):
        self._adapters[nome_plataforma.lower()] = adapter

    def autenticar_plataforma(self, nome_plataforma: str, credenciais: Dict[str, Any]) -> bool:
        adapter = self._adapters.get(nome_plataforma.lower())
        if not adapter:
            print(f"Plataforma {nome_plataforma} não encontrada.")
            return False
        return adapter.autenticar(credenciais)

    def publicar_conteudo(self, nome_plataforma: str, conteudo: Conteudo) -> Publicacao:
        adapter = self._adapters.get(nome_plataforma.lower())
        if not adapter:
            raise ValueError(f"Plataforma {nome_plataforma} não encontrada.")
        return adapter.publicar_conteudo(conteudo)

    def obter_publicacoes_recentes(self, nome_plataforma: str, limite: int = 10) -> List[Publicacao]:
        adapter = self._adapters.get(nome_plataforma.lower())
        if not adapter:
            raise ValueError(f"Plataforma {nome_plataforma} não encontrada.")
        return adapter.obter_publicacoes_recentes(limite)

    def obter_estatisticas_publicacao(self, nome_plataforma: str, publicacao_id: str) -> Estatisticas:
        adapter = self._adapters.get(nome_plataforma.lower())
        if not adapter:
            raise ValueError(f"Plataforma {nome_plataforma} não encontrada.")
        return adapter.obter_estatisticas_publicacao(publicacao_id)

    def agendar_publicacao(self, nome_plataforma: str, conteudo: Conteudo, data_agendamento: datetime) -> Publicacao:
        adapter = self._adapters.get(nome_plataforma.lower())
        if not adapter:
            raise ValueError(f"Plataforma {nome_plataforma} não encontrada.")
        return adapter.agendar_publicacao(conteudo, data_agendamento)


# Exemplo de uso
if __name__ == "__main__":
    gerenciador = GerenciadorMidiaSocial()

    # Inicializar Adapters e APIs Mock
    twitter_api = TwitterMockAPI()
    twitter_adapter = TwitterAdapter(twitter_api)
    gerenciador.adicionar_plataforma("Twitter", twitter_adapter)

    instagram_api = InstagramMockAPI()
    instagram_adapter = InstagramAdapter(instagram_api)
    gerenciador.adicionar_plataforma("Instagram", instagram_adapter)

    linkedin_api = LinkedInMockAPI()
    linkedin_adapter = LinkedInAdapter(linkedin_api)
    gerenciador.adicionar_plataforma("LinkedIn", linkedin_adapter)

    tiktok_api = TikTokMockAPI()
    tiktok_adapter = TikTokAdapter(tiktok_api)
    gerenciador.adicionar_plataforma("TikTok", tiktok_adapter)

    # Autenticar
    print("\n--- Autenticação ---")
    if gerenciador.autenticar_plataforma("Twitter", {"api_key": "mock_twitter_key", "api_secret": "mock_twitter_secret"}):
        print("Twitter autenticado com sucesso!")
    else:
        print("Falha na autenticação do Twitter.")

    if gerenciador.autenticar_plataforma("Instagram", {"access_token": "mock_instagram_token"}):
        print("Instagram autenticado com sucesso!")
    else:
        print("Falha na autenticação do Instagram.")

    if gerenciador.autenticar_plataforma("LinkedIn", {"client_id": "mock_linkedin_client", "client_secret": "mock_linkedin_secret"}):
        print("LinkedIn autenticado com sucesso!")
    else:
        print("Falha na autenticação do LinkedIn.")

    if gerenciador.autenticar_plataforma("TikTok", {"api_key": "mock_tiktok_key", "secret_key": "mock_tiktok_secret"}):
        print("TikTok autenticado com sucesso!")
    else:
        print("Falha na autenticação do TikTok.")

    # Publicar Conteúdo
    print("\n--- Publicando Conteúdo ---")
    conteudo_twitter = Conteudo(id="1", texto="Olá Twitter! #AdapterPattern", autor="AgenciaMarketing")
    publicacao_twitter = gerenciador.publicar_conteudo("Twitter", conteudo_twitter)
    print(f"Publicado no Twitter: {publicacao_twitter.url}")

    conteudo_instagram = Conteudo(id="2", texto="Nova foto no Instagram! #MarketingDigital", midia_url="http://example.com/photo.jpg", autor="AgenciaMarketing")
    publicacao_instagram = gerenciador.publicar_conteudo("Instagram", conteudo_instagram)
    print(f"Publicado no Instagram: {publicacao_instagram.url}")

    conteudo_linkedin = Conteudo(id="3", texto="Artigo interessante sobre Adapters no LinkedIn. #Tech", autor="AgenciaMarketing")
    publicacao_linkedin = gerenciador.publicar_conteudo("LinkedIn", conteudo_linkedin)
    print(f"Publicado no LinkedIn: {publicacao_linkedin.url}")

    conteudo_tiktok = Conteudo(id="4", texto="Confira nosso novo vídeo no TikTok!", midia_url="http://example.com/video.mp4", autor="AgenciaMarketing")
    publicacao_tiktok = gerenciador.publicar_conteudo("TikTok", conteudo_tiktok)
    print(f"Publicado no TikTok: {publicacao_tiktok.url}")

    # Obter Publicações Recentes
    print("\n--- Publicações Recentes ---")
    publicacoes_twitter = gerenciador.obter_publicacoes_recentes("Twitter", limite=1)
    for p in publicacoes_twitter:
        print(f"Twitter - {p.conteudo.texto}")

    publicacoes_instagram = gerenciador.obter_publicacoes_recentes("Instagram", limite=1)
    for p in publicacoes_instagram:
        print(f"Instagram - {p.conteudo.texto}")

    # Obter Estatísticas
    print("\n--- Estatísticas de Publicação ---")
    stats_twitter = gerenciador.obter_estatisticas_publicacao("Twitter", publicacao_twitter.id)
    print(f"Twitter ({publicacao_twitter.id}) - Curtidas: {stats_twitter.curtidas}, Comentários: {stats_twitter.comentarios}")

    stats_instagram = gerenciador.obter_estatisticas_publicacao("Instagram", publicacao_instagram.id)
    print(f"Instagram ({publicacao_instagram.id}) - Curtidas: {stats_instagram.curtidas}, Comentários: {stats_instagram.comentarios}")

    # Agendar Publicação
    print("\n--- Agendando Publicação ---")
    futuro = datetime.now() + timedelta(days=1)
    conteudo_agendado = Conteudo(id="5", texto="Publicação agendada para amanhã!", autor="AgenciaMarketing")
    publicacao_agendada_linkedin = gerenciador.agendar_publicacao("LinkedIn", conteudo_agendado, futuro)
    print(f"Publicação agendada no LinkedIn para {futuro}: {publicacao_agendada_linkedin.conteudo.texto}")


