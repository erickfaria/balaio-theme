# Escrita técnica com o Balaio

[Português](EDITORIAL.md) · [English](en/EDITORIAL.md) · [Exemplo HTML completo](../examples/editorial.pt-BR.html)

Cole os trechos desejados no editor HTML do post. Substitua dados, links relativos e créditos. Ao repetir trechos, use IDs únicos. Alternar modos do editor pode mudar o HTML. Confira o código salvo e a página publicada.

Use `<details><summary>Neste post</summary>…</details>` para um índice expansível. O tema desenha um chevron que acompanha a abertura. Deixe o texto do resumo sem setas. A busca mantém a lupa. Com JavaScript ativo, **Copiar** copia o código e informa o resultado.

## Diagramas e figuras

Uma figura pode abrir o artigo. Defina viewBox e dimensões proporcionais. O tema limita SVGs independentes e filhos de figure à coluna. Em um contêiner, adicione `class="balaio-diagram"` ao SVG externo. Cores internas, tamanho dos rótulos e estilos de ícones ficam com o autor. Cole apenas SVG estático revisado, sem scripts nem eventos.

```html
<figure>
  <svg viewBox="0 0 480 160" width="480" height="160" role="img"
       aria-labelledby="titulo-grafico" aria-describedby="descricao-grafico">
    <title id="titulo-grafico">Tendência observada</title>
    <desc id="descricao-grafico">A série sobe da esquerda para a direita.</desc>
    <path d="M10 145 L470 15" stroke="#22614c" stroke-width="5"/>
  </svg>
  <figcaption>Direção da mudança. A tabela de dados vem a seguir.</figcaption>
</figure>
```

Para desenhos simples, um `aria-label` curto pode nomear o gráfico. Forneça uma alternativa textual para mapas ou gráficos complexos. SVGs externos usam `img` com texto alternativo. [Capas e elegibilidade de imagens](DISCOVER.md).

## Código e saída do terminal

```html
<pre tabindex="0"><code class="language-python">for numero in range(2):
    print(numero)</code></pre>
<pre class="balaio-output" tabindex="0"><samp>0
1</samp></pre>
```

Use `code` diretamente dentro de `pre`. Escolha `language-python`, `language-r`, `language-julia`, `language-bash`, `language-sql`, `language-javascript`, `language-html`, `language-xml` ou `language-css`. O rótulo também aceita `data-language="R"` em qualquer dos elementos. Escape os sinais de menor, maior e o caractere &. A linguagem aparece como texto, sem biblioteca de realce. A cópia requer JavaScript e acesso seguro à área de transferência. Se falhar, selecione o texto original. Quebras, indentação e rolagem horizontal funcionam sem scripts.

## Componentes opcionais

| Finalidade | HTML |
| --- | --- |
| Informação, dica, atenção, curiosidade | `aside` com `balaio-info`, `balaio-tip`, `balaio-warning` ou `balaio-note` e título visível |
| Exercício e resposta | `section.balaio-exercise` com título e `details.balaio-solution` com `summary` |
| Referência, download, livro, vídeo | `p.balaio-reference`, `p.balaio-download`, `p.balaio-book`, `p.balaio-video`. Inclua citação ou link descritivo |
| Índice e notas | `details.post-toc` ou `details.guide-index`, `ol.footnotes` e links internos de ida e volta |
| Capítulos | `nav.collection-nav` com índice e links usando `rel="prev"` e `rel="next"` |

## Leitura e descoberta

A estimativa conta palavras separadas por espaços a 200 por minuto, incluindo código. Uma classe `.reading-time` no texto evita outra estimativa. A data original segue a configuração do Blogger. Com datas ISO disponíveis, o script exibe edições feitas pelo menos 24 horas depois. É uma aproximação. Marque correções relevantes com `<p class="balaio-update"><time itemprop="dateModified" datetime="2026-12-04">4 de dezembro de 2026</time> …</p>` usando a data real. O tema preserva índices existentes e dispensa a barra de progresso.

Em artigos comuns, a paginação usa URLs vizinhas quando disponíveis. Abrir Leituras relacionadas consulta uma única listagem pública do primeiro marcador, no mesmo domínio, com até seis candidatos e limite de seis segundos. Exibe até três links distintos, excluindo o caminho atual e os destinos da navegação. O link do marcador funciona sem scripts e em falhas. Artigos com `collection-nav` ou `series-nav` mantêm sua ordem de capítulos. Adicione uma das classes a menus manuais antigos. A seleção depende dos marcadores editoriais.
