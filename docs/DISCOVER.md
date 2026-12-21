# Google Discover e imagens de capa

[Português](DISCOVER.md) · [English](en/DISCOVER.md) · [SEO](SEO.md)

Uma página indexada que segue as políticas do Google pode ser elegível. Nenhuma tag, formato ou teste garante inclusão, posição ou tráfego. Comece com título preciso, artigo original e útil, autoria clara e uma imagem que ajude a entender o conteúdo.

## Como publicar uma capa

1. Escolha uma imagem pública em HTTPS que represente o artigo. Prefira uma composição horizontal de qualidade, com pelo menos 1200 pixels de largura, mais de 300 mil pixels no total e, se possível, proporção 16:9. Um original de 1280 × 720 atende às dimensões. Mantenha o assunto principal perto do centro. Evite logotipos, faixas com muito texto e ampliação artificial.
2. Coloque a primeira imagem relevante no corpo. Troque a URL, a descrição, a legenda e as dimensões do exemplo pelos valores reais. O tema preserva a abertura do texto sem repetir a capa.
3. Confira a imagem e a canonical no código-fonte publicado. Teste no celular, inspecione a URL no Search Console e compartilhe o link. O Google e as redes podem guardar uma prévia em cache, recortar ou escolher outra imagem.

```html
<figure>
  <img src="https://example.org/inclinacao.webp" width="1280" height="720"
       alt="A inclinação aumenta muito após a sexta observação."
       decoding="async">
  <figcaption>Figura 1. A segunda metade da série.</figcaption>
</figure>
```

Carregue imediatamente a provável imagem principal da primeira tela. Use `loading="lazy"` nas secundárias abaixo dela. Reserve `fetchpriority="high"` para uma candidata a LCP identificada por medição. O Blogger pode reescrever URLs e dimensões do conteúdo. O tema não consegue deduzir resolução, licença ou significado.

## Como funciona a seleção

- O cabeçalho nativo fornece a imagem Open Graph quando a reconhece. Artigos podem referenciar a imagem em Microdata. Uma capa rasterizada pode solicitar cartão grande no Twitter. Miniaturas de vídeo e SVG têm suporte variável. Confira se o original é público, relevante e grande o bastante.
- Destaques e cards de busca, arquivo e marcadores usam a primeira imagem ou a miniatura nativa. Quando o Blogger devolve versões distintas, o navegador pode escolher 320w ou 640w. Os quadros usam `scale-down` para preservar a ilustração. Imagens pequenas podem deixar margens. Hospedagens externas podem exigir o download do original completo. Otimize antes de enviar.
- A capa é opcional. Sem as duas URLs, o texto ocupa toda a largura do card. Arquivos removidos ou bloqueados em URLs existentes precisam de correção no artigo.
- SVG inline pode abrir o artigo, mas não tem URL de imagem própria. O Google Imagens aceita SVG externo em `img src`. Um mensageiro pode ignorá-lo. Para compartilhamento, prefira uma imagem editorial WebP, JPEG ou PNG. [Exemplo de SVG](EDITORIAL.md).
- Artigos públicos recebem `max-image-preview:large`. O tema preserva as regras nativas e cabeçalhos HTTP, sem forçar indexação ou seguimento de links. O Google aplica a restrição mais específica entre as aplicáveis. Para manter prévias menores, remova a tag conforme o [guia de personalização](CUSTOMIZATION.md).

[Orientações do Discover](https://developers.google.com/search/docs/appearance/google-discover) · [Google Imagens](https://developers.google.com/search/docs/appearance/google-images) · [Diretivas de robôs](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
