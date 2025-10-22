# Sistema de Integração de APIs de Mídia Social com Padrão Adapter

Este projeto demonstra a implementação de um sistema unificado para gerenciar múltiplas redes sociais utilizando o padrão de design **Adapter**.

## Funcionalidades

*   **Interface Unificada**: Interaja com diferentes plataformas de mídia social através de uma única interface.
*   **Adapters**: Adapters específicos para Twitter, Instagram, LinkedIn e TikTok (usando APIs mock) traduzem as chamadas para as APIs de cada plataforma.
*   **Modelos de Dados Unificados**: `Conteudo`, `Publicacao` e `Estatisticas` para representação consistente de dados.
*   **Gerenciador Centralizado**: Um gerenciador que orquestra a autenticação, publicação, agendamento e recuperação de dados em diversas plataformas.

## Estrutura do Projeto

.
├── social_media_manager.py         # Interface e modelos de dados
├── twitter_mock_api.py             # Mock da API do Twitter
├── twitter_adapter.py              # Adapter para o Twitter
├── instagram_mock_api.py           # Mock da API do Instagram
├── instagram_adapter.py            # Adapter para o Instagram
├── linkedin_mock_api.py            # Mock da API do LinkedIn
├── linkedin_adapter.py             # Adapter para o LinkedIn
├── tiktok_mock_api.py              # Mock da API do TikTok
├── tiktok_adapter.py               # Adapter para o TikTok
├── social_media_manager_client.py  # Gerenciador e exemplo de uso
├── class_diagram.puml              # Definição do diagrama de classes (PlantUML)
├── class_diagram.png               # Imagem do diagrama de classes
└── README.md                       # Este arquivo
Plain Text

## Como Executar

1.  Certifique-se de ter Python 3.x instalado.
2.  Execute o arquivo `social_media_manager_client.py`:

    ```bash
    python3 social_media_manager_client.py
    ```

    Isso demonstrará a autenticação, publicação, obtenção de publicações e estatísticas para as plataformas configuradas.

## Diagrama de Classes

![Diagrama de Classes](class_diagram.png)

---

**Autor:** Diego Rover
**Data:** 22 de Outubro de 2025
