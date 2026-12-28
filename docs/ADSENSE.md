# AdSense no Balaio

[English](en/ADSENSE.md) · [Português](ADSENSE.md)

O Balaio insere blocos de display responsivos da sua conta AdSense. Vincule o blog e conclua a análise do site em **Blogger → Ganhos** ou no AdSense. Em **Privacidade e mensagens** no AdSense, configure o consentimento para o seu público. Confira o status do site e as instruções de ads.txt antes de medir a entrega. [Configuração do Blogger](https://support.google.com/blogger/answer/1269077?hl=pt-BR) · [Requisitos de consentimento do Google](https://support.google.com/adsense/answer/13554116?hl=pt-BR)

1. No AdSense, abra **Anúncios → Por bloco de anúncios** e crie blocos responsivos de **Display** para as posições que quiser usar. Copie os valores de `data-ad-client` e `data-ad-slot` do código gerado.
2. Em **Blogger → Tema → Editar HTML**, procure `adsensePublisher`. Cole seu ID `ca-pub-…` entre as aspas duplas em `value='""'`. Preencha as posições da mesma forma e deixe as demais vazias. O tema já inclui o carregador do AdSense. Do código gerado, você só precisa dos IDs.
3. Desative os anúncios automáticos para esse site se for usar as posições do Balaio. Remova qualquer carregador antigo do AdSense inserido manualmente. Confira o blog no celular e no computador usando URLs reais. A entrega pode demorar. Nunca clique nos próprios anúncios.

| Configuração | Posição |
| --- | --- |
| `adsenseHomeSlot` | Depois do quinto post quando há um sexto, inclusive se veio pela continuação da home. |
| `adsenseStartSlot` | Depois da autoria e antes do texto em posts com pelo menos 400 palavras em parágrafos. |
| `adsenseMiddleSlot` | Perto do meio em posts com pelo menos 700 palavras em parágrafos, entre dois parágrafos completos com texto suficiente dos dois lados. |
| `adsenseEndSlot` | Depois do texto em posts com pelo menos 180 palavras em parágrafos. |

Uma linha fina e o rótulo **Anúncios** separam os blocos do conteúdo. Posts com parágrafos agrupados em contêineres podem receber os blocos de início e fim. O bloco do meio precisa de parágrafos vizinhos no nível principal do HTML do post. Para pular um post, adicione `class="balaio-no-ads"` a um elemento do conteúdo no editor HTML. Limpe o ID de editor para desativar as quatro posições.

O tema solicita os blocos quando o leitor se aproxima deles e reserva espaço para reduzir mudanças de layout. A entrega e o consentimento dependem da configuração no Google. Mantenha o conteúdo editorial em destaque. [Políticas de posicionamento](https://support.google.com/adsense/answer/1346295?hl=pt-BR)
