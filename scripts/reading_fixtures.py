"""Generate synthetic post bodies. No Blogger compiler or external content."""
from base64 import b64decode
from html import escape
from pathlib import Path
import re

from build_locales import TRANSLATIONS

ROOT = Path(__file__).resolve().parents[1]
WIDTHS = (320, 375, 390, 768, 1024, 1440)
CASES = ('science', 'python', 'svg', 'plain', 'webp', 'video', 'table', 'series', 'page', 'migrated')


def bodies(locale):
    en = locale == 'en'
    editorial = (ROOT / f'examples/editorial.{locale}.html').read_text()
    text = ('Record the value and repeat the observation.' if en else
            'Registre o valor e repita a observação.')
    languages = {
        'python': 'for x in range(10):\n    print(x)\n# ' + '0123456789' * 60,
        'r': 'mean(c(2, 5, 3))', 'julia': 'sum([2, 5, 3]) / 3',
        'bash': 'printf "%s" "$HOME"', 'sql': 'SELECT AVG(x) FROM samples;',
        'javascript': 'console.log("<script>");', 'html': '<p>A &amp; B</p>',
        'xml': '<data value="3"/>', 'css': 'p { color: green; }',
    }
    code = ''.join(f'<pre tabindex="0"><code class="language-{lang}">{escape(value)}</code></pre>'
                   for lang, value in languages.items())
    headings = ''.join(f'<th scope="col">X{i}</th>' for i in range(20))
    cells = ''.join(f'<td>{i}.1234567</td>' for i in range(20))
    return {
        'science': f'<h2>{text}</h2><blockquote>{text}</blockquote>' + f'<p>{text * 8}</p>' * 40,
        'python': code + '<pre class="balaio-output" tabindex="0"><samp>0\n1</samp></pre>',
        'svg': editorial.split('</figure>')[0] + '</figure><p><svg width="16" height="16" '
               'viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7"/></svg> ' + text + '</p>',
        'plain': f'<p>{text}</p>',
        'webp': '<figure><img src="cover.webp" alt="1 + 1" width="1280" height="720">'
                '<figcaption>1 + 1</figcaption></figure>',
        'video': '<div class="video"><iframe src="about:blank" title="Video" loading="lazy"></iframe></div>',
        'table': f'<table tabindex="0"><caption>{text}</caption><thead><tr>{headings}</tr></thead>'
                 f'<tbody><tr>{cells}</tr></tbody></table>',
        'series': editorial,
        'page': f'<h2>{text}</h2><p>{text}</p>',
        'migrated': '<div class="wp-caption aligncenter" style="width:1100px">'
                    '<img src="observation.svg" alt="Orbit" width="1090" height="800"></div>'
                    '<p>' + 'https://example.org/' + 'long-slug-' * 60 + '</p>',
    }


def generate(out, page, source):
    """Keep CDATA comments exactly as delivered. Simulate only native data values."""
    # Original lossless 1280 × 720 geometric sample, embedded to avoid an image library.
    (out / 'cover.webp').write_bytes(b64decode(
        b'UklGRngAAABXRUJQVlA4TGwAAAAv/8SzAA9wtvrXtL/rff7jAYwjSW4iicBIjbB5eQ9PmY7o/wQE/ud//ud//ud/'
        b'/uf/0uo0H3f/G+ZT/uO/atM8z3PkP/5rExvnR3v+K4pc3MXwLv/xX/vXF/mP/ypG/M///M///M///M//GTg='
    ))
    tools = re.search(r"<script id='reading-tools'.*?</script>", source, re.S)[0]
    discovery = re.search(r"<script id='related-posts'.*?</script>", source, re.S)[0]
    for locale in ('pt-BR', 'en'):
        for name, body in bodies(locale).items():
            static = name == 'page'
            title = ('Observations' if locale == 'en' else 'Observações') + ' · ' + name
            metadata = '' if static else '''
              <meta itemprop="dateModified" content="2026-12-04T15:00:00Z">
              <div class="meta"><time datetime="2026-12-01T12:00:00Z" itemprop="datePublished">2026-12-01</time></div>'''
            related = '' if static or name == 'series' else '''
              <details class="related"><summary>Leituras relacionadas</summary>
                <ul aria-live="polite"></ul><a href="/search/label/Math">Mais sobre Math</a></details>'''
            script = (discovery if related else '') + ('' if static else tools)
            content = f'''<div class="content-grid article-grid"><div class="main section">
              <div class="widget Blog" id="Blog1"><article class="article">
              <h1>{title}</h1>{metadata}<div class="post-body">{body}</div>{related}
              <nav class="pager"><a href="index.html">Voltar ao início</a></nav>
              {script}</article></div></div></div>'''
            markup = page(title, content)
            if locale == 'en':
                for pt, en in TRANSLATIONS.items():
                    markup = markup.replace(pt, en)
                markup = markup.replace('lang="pt-BR"', 'lang="en"')
            (out / f'{name}.{locale}.html').write_text(markup, encoding='utf-8')
