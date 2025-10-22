# Sistema de Integração de APIs de Mídia Social com Padrão Adapter

Este projeto demonstra a implementação de um sistema unificado para gerenciar múltiplas redes sociais utilizando o padrão de design **Adapter**.

## Funcionalidades

*   **Interface Unificada**: Interaja com diferentes plataformas de mídia social através de uma única interface.
*   **Adapters**: Adapters específicos para Twitter, Instagram, LinkedIn e TikTok (usando APIs mock) traduzem as chamadas para as APIs de cada plataforma.
*   **Modelos de Dados Unificados**: `Conteudo`, `Publicacao` e `Estatisticas` para representação consistente de dados.
*   **Gerenciador Centralizado**: Um gerenciador que orquestra a autenticação, publicação, agendamento e recuperação de dados em diversas plataformas.

## Como Executar

1.  Certifique-se de ter Python 3.x instalado.
2.  Execute o arquivo `social_media_manager_client.py`:

    ```bash
    python3 social_media_manager_client.py
    ```

    Isso demonstrará a autenticação, publicação, obtenção de publicações e estatísticas para as plataformas configuradas.

## Diagrama de Classes

![Diagrama de Classes](diagrama_de_classe.png)

---

**Autor:** Diego Rover
**Data:** 22 de Outubro de 2025
