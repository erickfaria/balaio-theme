# Acessibilidade para autores e manutenção

[Português](ACCESSIBILITY.md) · [English](en/ACCESSIBILITY.md) · [Exemplos editoriais](EDITORIAL.md)

A meta é atender às [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/). Testes automáticos cobrem parte dos critérios. A página publicada combina gadgets do Blogger, tema e conteúdo do autor.

## Checklist de autoria

- Mantenha apenas o título do post como H1. Comece as seções em H2, depois H3. Use destinos únicos e nomes claros nos links internos.
- Descreva a finalidade de cada imagem informativa no alt. Deixe vazio o alt de imagens decorativas. Nomeie e descreva os gráficos. Dê uma tabela ou explicação equivalente para figuras complexas. Evite distinções que dependam só de cor.
- Use legenda, cabeçalhos e scope nas tabelas. Adicione `tabindex="0"` em tabelas largas e blocos pré-formatados para rolagem por teclado sem JavaScript. Evite larguras fixas, fontes sobrescritas e rolagens aninhadas.
- Escreva links descritivos e forneça legendas e transcrições. Dê títulos aos iframes. Nomeie o summary de cada seção expansível. Abra as seções desejadas antes da impressão.
- Confira cores personalizadas com contraste mínimo de 4,5:1 no texto comum e 3:1 em texto grande e controles relevantes. Confira alvos de pelo menos 24 × 24 pixels CSS ou as exceções de espaçamento aplicáveis.

## Conferência manual para lançamento

Use Tab desde o atalho para o conteúdo até busca, Assuntos, links, notas, soluções, cópia e leituras relacionadas. Confira Enter, Espaço, Shift+Tab e foco visível sem obstrução. Teste movimento reduzido, zoom de 200% e reorganização a 320 pixels CSS. Reserve rolagem local ao conteúdo que exige duas dimensões. Use um leitor de tela para conferir retorno da cópia, datas e navegação. Repita com scripts bloqueados, imagens quebradas e título longo. Confira separadamente a dependência de JavaScript do gadget nativo de contato.

[Registro de validação](VALIDATION.md) · [Coordenadas SVG](https://www.w3.org/TR/SVG2/coords.html)
