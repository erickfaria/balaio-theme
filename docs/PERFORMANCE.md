# Performance e um tema Blogger limpo

[English](en/PERFORMANCE.md) · [Português](PERFORMANCE.md)

O tema atual usa navegação nativa, fontes abertas Inter e Newsreader e corpo de leitura em 24px. O Blogger chama a integração de Analytics quando existe um ID nas Configurações. [Analytics](ANALYTICS.md) · [Validação](VALIDATION.md).

## 0.3.0 em comparação com a rc.1

Tamanhos locais em bytes com gzip, obtidos com `python3 scripts/compare_weight.py f3b9e81`. O XML em português passou de 13.690 para 13.271, o CSS de 4.949 para 5.051, a continuação da página inicial de 2.398 para 2.008, as leituras relacionadas de 1.277 para 1.028 e os recursos de leitura de 1.249 para 1.247. O XML já inclui esses componentes.

Na lista da página inicial publicada com a rc.1, oito miniaturas WebP somaram 552.108 bytes em downloads individuais. A lista da versão estável dispensa essas imagens. A transferência real depende da rolagem, do dispositivo e do cache. Essa comparação não mede os Core Web Vitals.

## Custo e metas da 0.3.0-rc.1

Execute `python3 scripts/compare_weight.py 626ab4d` em um clone com esse commit. Valores em bytes brutos / gzip do XML em português e blocos isolados. O XML contém os blocos e o Blogger o compila. As linhas não devem ser somadas nem interpretadas como tráfego da página.

| Component / Componente | rc.18 | 0.3.0-rc.1 |
| --- | ---: | ---: |
| XML | 41289 / 10254 | 56469 / 13690 |
| CSS | 17515 / 4250 | 20545 / 4949 |
| home-continuation | 7145 / 2398 | 7145 / 2398 |
| reading-tools | 0 / 0 | 2960 / 1249 |
| related-posts | 0 / 0 | 3080 / 1277 |

O CSS acrescenta 699 bytes gzip. A home dispensa ambos os scripts novos. Artigos recebem os recursos de leitura. Artigos com marcadores e sem série manual reconhecida podem receber o script de relacionados. Páginas estáticas recebem os recursos de leitura apenas com blocos pré-formatados ou tabelas. A lista de relacionados consulta uma página nativa ao abrir e pode carregar até três miniaturas sob demanda. Nenhuma fonte ou rastreador adicional é necessário.

Metas de [Core Web Vitals](https://web.dev/articles/vitals) no percentil 75 de celular e computador separadamente. LCP ≤ 2,5 s, INP ≤ 200 ms e CLS ≤ 0,1. Compare URLs, configurações, conteúdo e períodos equivalentes no Search Console ou CrUX quando houver amostra suficiente. Meça o peso das imagens no blog publicado. A comparação local em gzip não demonstra desempenho em campo.

## Como o tema limita o trabalho

- Uma folha Google Fonts e duas pré-conexões, com `display=swap` e fontes locais de reserva. Inter mantém os pesos 400–750. Newsreader mantém os pesos 400–700 e usa tamanho óptico fixo em 24 para reduzir o WOFF2. [Licenças](PROVENANCE.md).
- Dois destaques em HTML e paginação nativa. Uma home com posts abaixo da meta e link para publicações antigas pode incluir o script de continuação. Ele espera o HTML inicial e consulta até quatro páginas com prioridade baixa por padrão. [Configuração da home](HOME.md).
- Parsing em template inerte; o tema lê somente o widget Blog1 da resposta e reconstrói as entradas com nós de texto e links. Scripts, eventos e estilos recebidos não são inseridos no documento ativo. A paginação nativa permanece disponível em caso de falha.
- Miniaturas decorativas têm espaço reservado e decodificação assíncrona. Só o primeiro card solicita carregamento imediato. Quando o Blogger oferece dois tamanhos distintos, o navegador escolhe entre 320w e 640w. A URL original continua disponível como alternativa. Artigos sem miniatura continuam legíveis.
- Título por página, canonical e metadados do Blogger, com microdados do conteúdo visível. Sem scripts especiais para rastreadores ou metadados duplicados.
- A seção lateral legada é reservada ao editor de Layout para manter o local dos gadgets durante a migração. Confira o editor e o HTML público após importar o XML.

Compare a home curta e a paginação nativa após importar o tema. Meça o carregamento em uma conexão móvel para avaliar o efeito do agendamento e da prioridade declarada.

## Medições anteriores

Em 11/10/2026, as respostas oficiais de fontes mostraram 13.667 → 3.772 bytes de CSS descomprimido ao solicitar intervalos variáveis. Apontavam para os mesmos dez URLs de arquivos de fontes: é redução da folha CSS, sem comprovação de menos fontes baixadas. Respostas variam com navegador e cache.

O HTML inicial da home rc.3 tinha 37.049 bytes descomprimidos (9.744 em gzip). Um artigo tinha 44.477 bytes (11.048 em gzip), incluindo 10.086 bytes da lateral oculta. Os recursos nativos de CSS/JavaScript de widgets do Blogger tinham 36.892/152.070 bytes descomprimidos e continuam habilitados. Essas observações não são notas Lighthouse, Core Web Vitals ou prova de melhoria de ranking. Não houve comparação de velocidade em produção com a recuperação.

## Manter sua instalação rápida

1. Escolha no Blogger quantos posts fazem sentido na home. Use `homePageLimit` com valor 0 no XML para manter apenas a paginação nativa. [Configuração da home](HOME.md).
2. Confira os gadgets opcionais herdados no editor de Layout após instalar o tema.
3. Redimensione/comprima imagens antes do envio, informe dimensões e texto alternativo. Mantenha imagens iniciais do artigo com carregamento imediato; use carregamento lento nas posteriores. [Imagens no navegador](https://web.dev/articles/browser-level-image-lazy-loading).
4. Evite larguras fixas e excesso de estilos/scripts nos posts. Use o [exemplo de postagem](POSTS.md) e uma quebra de expansão depois de introduções longas.
5. Para fontes do dispositivo, remova os três links Google Fonts do cabeçalho XML. Ao hospedar fontes, preserve seus avisos OFL. [Licenças](PROVENANCE.md).
6. Preencha descrições de pesquisa do blog e de cada post. O tema usa o cabeçalho nativo; ele não inventa resumos. [SEO](SEO.md).

## Conferir no blog publicado

Após importar, confira dois destaques e posts abaixo, paginação correta, artigo, página fixa, busca, celular, ausência de rolagem horizontal e console sem erros. Teste uma conexão lenta e JavaScript desligado. Use resultados reais de PageSpeed Insights/Search Console para avaliar velocidade e indexação; conteúdo, imagens, anúncios, gadgets e a plataforma afetam o resultado.

`make check` valida XML, idiomas, documentação e código. `make preview` gera casos visuais e de continuação, incluindo uma home que começa com apenas dois posts. A prévia não compila o XML no Blogger. O Actions executa checks e gera artefatos identificados pelo commit.

## Navegação nativa

Os gadgets Páginas e Menu entregam os links em HTML. O tema dispensa consultas ao feed de páginas. [Configuração do menu](PAGES.md).

## Contato opcional — rc.13

O widget nativo é declarado apenas para páginas estáticas, em seção própria. Um marcador no conteúdo ativa sua apresentação por CSS `:has()`, sem detecção de URL, JavaScript adicional, consulta de feed ou biblioteca nova. O markup do formulário também existe, oculto, nas demais páginas estáticas; não é renderizado na home nem nos posts. O envio depende do runtime nativo do Blogger, que o tema não copia nem substitui. [Configuração](CONTACT.md).
