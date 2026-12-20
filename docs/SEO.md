# SEO e descoberta em buscas com IA

[Português](SEO.md) · [English](en/SEO.md)

O tema fornece uma base técnica. Posição, indexação e citações também dependem do conteúdo publicado, das configurações do Blogger e dos buscadores. Não existe posição garantida nem um botão universal de “SEO para LLM”.

## O que o tema faz

- Em artigos e páginas estáticas, o título do documento apresenta o nome do conteúdo antes do nome do blog quando ambos estão disponíveis. A home e as listagens usam o título nativo. O `all-head-content` do Blogger fornece canonical, descrições de pesquisa, feeds, compartilhamento e regras de indexação configuradas. Evite inserir blocos duplicados de metadados.
- Usa título principal em artigos, páginas e listagens fora da home. A apresentação editável fornece o H1 da home; preserve um H1 significativo ao personalizá-la.
- Identifica o conteúdo visível dos artigos com microdados schema.org `BlogPosting`: título, autor, corpo e permalink. Páginas estáticas usam `WebPage`. Essa abordagem dispensa montar JSON com texto não escapado de posts. Não inventa datas, avaliações, organização ou credenciais editoriais.
- Oferece links HTML, leitura responsiva e imagens decorativas dos cards com alt vazio, dimensões e decodificação assíncrona. Imagens informativas dentro dos posts ainda precisam de texto alternativo escrito por você.

## Responsabilidades e limites da plataforma

| Local | Origem e comportamento |
| --- | --- |
| Cabeçalho | O único `all-head-content` do Blogger fornece canonical, descrições configuradas, feeds, controles de robôs e OG nativo de título, URL, descrição e imagem quando presente. A indexação de buscas, marcadores e arquivos permanece nas configurações do Blogger. |
| Compartilhamento | O Balaio fornece tipo e nome do site no OG, localidade quando há idioma e país, título, descrição configurada e cartão Twitter. Uma capa reconhecida que não seja vídeo pode gerar cartão grande. Este layout não fornece dimensões nem alt da imagem OG final. Não use o título ou a URL de redimensionamento para adivinhar esses dados. |
| Início | Uma entidade WebSite identifica o site pelo nome. Blog separado e BreadcrumbList exigiriam identidade distinta ou hierarquia real. Marcadores podem se sobrepor e não constituem uma trilha hierárquica. |
| Artigo | BlogPosting inclui URL canônica, mainEntityOfPage, título, corpo, idioma, texto dos marcadores, imagem disponível, descrição, datas ISO e autoria Person quando fornecida. Páginas estáticas usam WebPage. A autoria não determina o responsável pela publicação, então publisher foi omitido. |

**Descrições.** Escreva uma descrição de pesquisa individual no Blogger. A [API pública de posts](https://developers.google.com/blogger/docs/3.0/reference/posts) não tem campo específico para ela. Nos artigos observados com Microdata apenas no corpo, faltava a descrição no cabeçalho e o OG herdava o resumo do blog. O Blog1 pode usar um trecho do artigo nos microdados. Esse trecho e as datas do gadget não estão disponíveis no cabeçalho do layout versão 2. O tema não consegue transferir propriedades do corpo para o cabeçalho, inferir `article:published_time` e `article:modified_time` ali ou substituir o OG nativo genérico sem risco de duplicação. Confira o HTML inicial, inclusive após publicar por automação.

**Conteúdo importado.** Verificações textuais evitam adicionar propriedades comuns já presentes no HTML do artigo. Um exemplo de código também pode conter essas palavras. Confira casos incomuns manualmente. Prefira uma única entidade de artigo. Teste a URL real no [Schema.org](https://validator.schema.org/) e no [teste do Google](https://search.google.com/test/rich-results). Compare as prévias no WhatsApp, Telegram, LinkedIn e Facebook após a importação. Cache e suporte variam entre plataformas.

**Auditoria.** O auditor também aponta IDs duplicados, URLs inválidas de compartilhamento, divergência entre canonical e OG, cartões grandes sem imagem e regras de prévia mais restritivas. Confira robots.txt, regras por agente e cabeçalhos HTTP separadamente. [Discover e capas](DISCOVER.md) · [Artigos no Google](https://developers.google.com/search/docs/appearance/structured-data/article) · [Snippets](https://developers.google.com/search/docs/appearance/snippet) · [BlogPosting](https://schema.org/BlogPosting) · [Open Graph](https://ogp.me/) · [Expressões do Blogger](https://blogger.googleblog.com/2015/05/adding-new-expressions-to-blogger.html)

## Configure o Blogger antes de publicar

1. Em **Configurações → Privacidade**, habilite a visibilidade para mecanismos de pesquisa do blog público.
2. Em **Configurações → Metatags**, habilite a descrição de pesquisa e escreva uma descrição curta e fiel do blog. No editor de cada post, preencha **Descrição da pesquisa** com um resumo específico. Confira no HTML uma `meta name="description"` preenchida; o tema depende da saída nativa do Blogger.
3. Configure idioma e redirecionamentos HTTPS. Confira se os endereços alternativos redirecionam para a URL HTTPS preferida e se o canonical de cada artigo aponta para ele mesmo.
4. Revise robots.txt e tags de cabeçalho de robôs personalizados. Preserve exclusões intencionais de páginas privadas/busca; evite `noindex` ou bloqueios acidentais em artigos públicos. Não copie uma receita genérica de liberar tudo.
5. Verifique o domínio no [Google Search Console](https://search.google.com/search-console) e no [Bing Webmaster Tools](https://www.bing.com/webmasters/). Envie o `/sitemap.xml` do Blogger, inspecione artigos representativos e acompanhe erros de indexação.
6. Escreva títulos específicos, subtítulos úteis, links internos descritivos, referências e autoria visível. Mostre datas reais de publicação/atualização quando pertinentes. Evite excesso de palavras-chave e afirmações sem apoio. Comprima imagens e escreva texto alternativo no editor.
7. Após importar, teste home, artigo, página estática, busca, marcador e paginação. Meça desempenho móvel no blog real; fixtures de prévia não comprovam Core Web Vitals.

[Guia de busca do Blogger](https://support.google.com/blogger/answer/41373?hl=pt-BR).

## Bing, DuckDuckGo e metabusca open source

Os posts nativos, links de paginação e microdados são HTML disponível sem JavaScript. A continuação da home adiciona posts para os leitores por JavaScript; rastreadores que não o executam encontram esses posts pelas páginas nativas e permalinks. Ela não substitui sitemap, canonical ou paginação e não garante indexação dos posts adicionais na home. [Funcionamento da home](HOME.md). Não restringe rastreadores por fornecedor. As permissões pertencem ao robots.txt do Blogger, aos cabeçalhos de robôs e a eventuais firewalls do domínio, não a uma lista especial no tema.

| Serviço | Caminho de descoberta | Ação de quem publica |
| --- | --- | --- |
| Bing | Bingbot e índice do Bing | Verifique no Bing Webmaster Tools, envie o sitemap e inspecione URLs públicas. |
| DuckDuckGo | DuckDuckBot e outras fontes, com resultados tradicionais vindos principalmente do Bing | Confira acesso de DuckDuckBot e Bingbot; não precisa de tag especial no tema. |
| SearXNG | Metabuscador open source com motores escolhidos por cada instância | Torne posts descobertos nessas fontes; os resultados variam entre instâncias. |
| Outros rastreadores independentes | Índices e políticas próprios | Preserve HTML público e links comuns; consulte a documentação do rastreador. |

Fontes: [controles de rastreamento do Bing](https://www.bing.com/webmasters/help/how-to-create-a-robots-txt-file-cb7c31ec), [fontes do DuckDuckGo](https://duckduckgo.com/duckduckgo-help-pages/results/sources), [documentação do SearXNG](https://docs.searxng.org/).

SearXNG é open source; Bing e DuckDuckGo não são apresentados aqui como buscadores open source. Evite inventar regras para `SearXNG-bot` ou copiar grupos separados sem conferir: grupos específicos podem substituir restrições do grupo geral. O auditor de HTML relata restrições com escopo de Googlebot, Bingbot, DuckDuckBot e OAI-SearchBot; robots.txt exige conferência separada.

## Busca com IA e escolhas de rastreamento

As buscas com IA do Google usam a base tradicional de SEO, sem exigir arquivo ou schema especial para IA. As páginas precisam ser indexáveis e elegíveis para snippets. [Documentação do Google](https://developers.google.com/search/docs/appearance/ai-features).

Na busca do ChatGPT, `OAI-SearchBot` faz descoberta; `GPTBot` atende ao treinamento de modelos de forma independente. `ChatGPT-User` atende a visitas iniciadas por usuários. Decida permissões de busca e treinamento separadamente; o tema não altera essas políticas. Confira robots.txt e eventuais regras de firewall do domínio. [Documentação oficial da OpenAI](https://developers.openai.com/api/docs/bots).

O repositório não gera `llms.txt`, instruções ocultas para IA ou sitemap substituto. O Blogger serve robots.txt e sitemaps fora do template.

## Inspecione o HTML renderizado

Sem dependências adicionais:

```sh
python3 scripts/audit_seo.py --url https://www.example.com/
python3 scripts/audit_seo.py --url https://www.example.com/2026/10/example.html --compare-mobile
python3 scripts/audit_seo.py --file /tmp/pagina-salva.html
```

Após importar, use `--compare-mobile` na home, em um artigo e em uma página estática. O auditor solicita `m=0` e `m=1` e compara título, canonical e descrição. A descrição ausente continua sendo um aviso em cada versão.

O relatório JSON verifica título, canonical, descrição, H1, idioma, ausência de alt, sintaxe JSON-LD e restrições de pesquisa. Código de saída 1 indica erro estrutural; avisos precisam de contexto e não alteram o código. O escopo de cada robô permanece no relatório. A auditoria **não** comprova indexação, completude de schema, acesso via robots.txt ou desempenho. Não execute sobre XML de template não compilado. Falhas HTTP são erros; redirecionamentos são seguidos e o HTML final é inspecionado.

[Performance e controles de carregamento](PERFORMANCE.md).

## Navegação no HTML inicial

Os links de Páginas e Menu chegam no HTML inicial, inclusive com JavaScript desligado. Use rótulos descritivos e selecione as páginas importantes no editor de Layout. [Configuração da navegação](PAGES.md).
