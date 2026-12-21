# Personalizar o Balaio

[English](en/CUSTOMIZATION.md) · [Português](CUSTOMIZATION.md)

## Conteúdo e navegação

- **Título e descrição:** ajuste o nome do blog e a descrição de pesquisa em Configurações. O cabeçalho mostra o nome do blog.
- **Abertura:** gadget **Apresentação** no Layout. Edite o texto, preservando uma única tag `<h1>`. Se remover o gadget, mantenha um único H1 descritivo na home.
- **Páginas:** escolha os links e a ordem em Layout. [Configuração da navegação](PAGES.md).
- **Menu:** adicione links extras de marcadores ou sites externos; evite duplicar Início.
- **Assuntos:** selecione marcadores no gadget nativo do cabeçalho; links manuais continuam possíveis no Menu.
- **Guias e projetos:** selecione poucos links duradouros no gadget da home; a faixa some quando estiver vazia. [Guia de referência](REFERENCE.md).
- **Lateral:** removida no layout em desenvolvimento; a busca permanece no cabeçalho.

## Cards de abertura

Na home, as duas primeiras publicações da página recebem o formato de card. Não há seleção manual por enquanto. Os posts seguintes aparecem uma única vez na lista. Busca, marcadores e arquivos usam apenas a lista comum. A continuação automática é exclusiva da home; veja [HOME.md](HOME.md) para meta de posts, limite de requisições e como desativá-la.

Se houver menos de dois posts, os cards exibem somente os disponíveis. Posts sem miniatura preservam título, resumo e autoria. Para mudar a quantidade, mantenha os limites dos dois loops coerentes no widget Blog: os cards usam `index < 2`, a lista começa em `index >= 2` e o título da lista aparece em `data:posts.size > 2`.

## Controles nativos de cores e fontes

A v0.3.0 inclui controles em **Tema → Personalizar → Avançado**, usando [variáveis de cor e fonte documentadas pelo Blogger](https://support.google.com/blogger/answer/46871?hl=en). Importe o XML atualizado primeiro em um blog de teste. Estes controles ainda precisam de confirmação no Designer publicado. Eles não existem na v0.1.0 estável anterior.

Os controles abrangem fundo da página, textos principal e secundário, links/botões, divisórias, superfícies pastel verde e areia, fonte da interface e fonte de posts/páginas. Escolha fundos claros e texto escuro. A paleta padrão passa na verificação de contraste mínimo de 4,5:1 para texto comum sobre as três superfícies de leitura/cards. Cores personalizadas precisam de nova conferência de contraste.

A interface começa em 17px e o corpo de posts/páginas em 24px, inclusive no celular. A fonte de leitura também se aplica aos títulos, preservando seus tamanhos responsivos. Largura de leitura, espaçamento e estrutura continuam definidos pelo tema: coluna centralizada, fundo simples e divisórias discretas.

Inter e Newsreader continuam como padrões abertos sob SIL OFL. Escolher outra fonte não adiciona seus arquivos ao repositório; confira a licença antes de redistribuir arquivos de fontes. Os links padrão do Google Fonts usam `display=swap` e fazem requisições a `fonts.googleapis.com` e `fonts.gstatic.com`.

### Editar diretamente o XML

No comentário CSS do início de `b:skin`, edite uma declaração `<Variable>`. Altere `default` e `value` ao definir um novo padrão no código; as escolhas do Designer instalado ficam em `value`. Exemplo:

```xml
<Variable name="washcolor" description="Superfície verde pastel" type="color" default="#edf5ef" value="#edf5ef"/>
```

Preserve a ligação entre as referências `$variavel` em `:root` e essas declarações. A prévia resolve os valores salvos e valida nomes ausentes ou duplicados. Para usar apenas fontes locais, remova os três links de fontes do `head` e configure `interfacefont` como `normal 400 17px system-ui, sans-serif` e `readingfont` como `normal 400 24px serif`. Fontes hospedadas por você podem usar URLs HTTPS em `@font-face`, preservando os avisos OFL.

`--reading-width:760px` e `--width:1120px` continuam como opções avançadas de CSS. Altere apenas após conferir o celular e o comprimento das linhas. No código do repositório, edite o português e regenere o inglês com `python3 scripts/build_locales.py`. Não precisa de ferramentas de build para editar diretamente um XML instalado no Blogger.

## Conferir mudanças

Gere novamente a prévia após editar o XML. Confira contraste, títulos longos, posts com e sem imagem e navegação por teclado. Mudanças nos dados ou widgets precisam ser verificadas também por importação num Blogger de teste.

## Idioma da interface

Use `theme/balaio.xml` para português ou `theme/balaio.en.xml` para inglês. Configure também o idioma do blog no Blogger. A versão inglesa é gerada com `python3 scripts/build_locales.py`; edite o português e regenere para preservar estilos iguais. Posts não são traduzidos pelo tema.

A MIT não exige crédito visível no site. Preserve os avisos de licença no código redistribuído.

## Páginas básicas

[Modelos de Sobre, Contato e Privacidade](PAGES.md): Sobre/Privacidade usam Lorem ipsum; Contato ativa o formulário nativo por um marcador no conteúdo da página, com qualquer URL. [Ativação simples](CONTACT.md). O XML não cria páginas nem substitui seu conteúdo. Código próprio MIT; fontes Inter/Newsreader SIL OFL.

## Layout compacto no celular

Em telas de até 800px, cabeçalho e apresentação usam espaçamento menor. Não há painel lateral ou arquivo mensal. As publicações usam a largura disponível do conteúdo. Posts e páginas estáticas preservam a estrutura de leitura e a paleta pastel.

## Fim dos posts e páginas

O layout público mantém o rodapé compacto com Denunciar abuso. Confira os gadgets mantidos no Layout após a migração.

O padrão de leitura é 24px com entrelinha de 1,75. Configurações salvas no Designer podem preservar um tamanho anterior: selecione 24px em **Fonte de posts e páginas** após importar, se necessário.

## Busca e espaços

A lupa fica ao lado do título em todas as larguras. Toque/clique nela ou use Enter/Espaço para abrir; Tab alcança o campo e Enter envia a busca nativa. Acione a lupa novamente para fechar. Na rc.10, o campo abre à esquerda, na mesma linha da lupa, com uma seta discreta para enviar. No celular, o nome cede seu espaço à busca enquanto ela está aberta; fechar restaura o nome sem deslocar o conteúdo. A transição breve respeita a preferência por movimento reduzido. O controle usa `details/summary`, sem JavaScript adicional. `.search` define a largura máxima do campo aberto; `.intro` e `.content-grid` controlam o intervalo antes das publicações. As margens nativas de `#introduction` e do gadget são zeradas para evitar espaço duplicado.

## Recursos opcionais de leitura

- Em `<b:with var='showThumbnails' value='true'>`, troque `true` por `false` no bloco card para ocultar miniaturas nos dois destaques da página inicial, nos marcadores, nos arquivos e na busca. **Mais leituras** e **Leituras relacionadas** usam apenas texto, inclusive após a paginação. Imagens do artigo e compartilhamento nativo permanecem.
- Remova apenas a meta tag `max-image-preview:large` para herdar o tamanho padrão de prévia. Mantenha `all-head-content`. [Discover](DISCOVER.md)
- Remova a chamada ao include `relatedPosts` para manter só o link nativo do assunto. Remova a chamada `readingTools` para desligar estimativa, exibição da atualização e controles de código. Guarde as definições para facilitar a restauração.
- As [classes editoriais](EDITORIAL.md) são opcionais. [Acessibilidade](ACCESSIBILITY.md) cobre cores, teclado e zoom.
