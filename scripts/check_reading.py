"""Run after build_preview.py with Playwright and Chromium. All requests stay local."""
import os
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright

from reading_fixtures import CASES, WIDTHS

PREVIEW = Path(__file__).resolve().parents[1] / 'preview'
ORIGIN = 'https://example.test'
# A simulated label page with self, duplicate and untrusted links and attributes.
LABEL = '<div id="Blog1">' + ''.join(
    f'<article class="post-card"><h2><a href="{url}" onclick="window.bad=1">{i}'
    '&lt;img src=x onerror=alert(1)&gt;</a></h2>'
    '<img class="post-image" src="https://example.test/observation.svg"></article>'
    for i, url in enumerate(['/python.en.html?m=1', 'javascript:alert(1)', '//external.test',
                             '/one', '/one?m=1', '/two', '/three', '/four'])
) + '</div>'


def check_chevron(page, selector):
    """The keyboard should open a native summary and rotate only its own marker."""
    summary = page.locator(selector)
    marker = """s => {
        const icon = getComputedStyle(s, '::before');
        return [getComputedStyle(s).listStyleType, icon.content, icon.transform];
    }"""
    before = summary.evaluate(marker)
    assert before[:2] == ['none', '""'] and before[2] != 'none', (selector, before)
    summary.press('Enter')
    assert summary.evaluate('s => s.parentElement.open')
    assert summary.evaluate(marker)[2] != before[2], selector


def exercise(browser, enabled):
    context = browser.new_context(java_script_enabled=enabled, reduced_motion='reduce')
    requests, errors = [], []

    def serve(route):
        url = urlsplit(route.request.url)
        if url.hostname != 'example.test':
            route.abort()
        elif url.path.startswith('/search/label/'):
            requests.append(url)
            if len(requests) == 1:
                route.fulfill(body=LABEL, content_type='text/html')
            else:
                route.fulfill(status=503)
        else:
            file = PREVIEW / url.path.lstrip('/')
            if file.is_file() and file.resolve().is_relative_to(PREVIEW):
                route.fulfill(path=file)
            else:
                route.fulfill(status=404)

    context.route('**/*', serve)
    page = context.new_page()
    page.set_default_timeout(5000)
    page.on('pageerror', lambda error: errors.append(str(error)))
    # Do not touch the real clipboard.
    page.add_init_script('''Object.defineProperty(navigator, "clipboard", {value:{
      async writeText(text) { if (window.deny) throw Error(); window.saved = text; }
    }});''')
    for locale in ('pt-BR', 'en'):
        for name in CASES:
            page.goto(f'{ORIGIN}/{name}.{locale}.html')
            assert page.locator('h1').count() == 1
            assert not page.locator('img:not([alt]), iframe:not([title])').count()
            assert page.evaluate('new Set(Array.from(document.querySelectorAll("[id]"), n=>n.id)).size === document.querySelectorAll("[id]").length')
            if name == 'series':
                assert page.locator('.collection-nav').count() == 1 and not page.locator('.related').count()
                for selector in ('.post-toc summary', '.balaio-solution summary'):
                    check_chevron(page, selector)
            if name == 'plain':
                assert not page.locator('article img,.post-image-link').count()
            if name == 'science' and enabled:
                text = page.locator('.meta').inner_text()
                assert ('min read' if locale == 'en' else 'min de leitura') in text
                assert page.locator('.meta time').count() == 2
            if name == 'python':
                assert page.locator('pre code').count() == 9
                assert page.locator('.code-tools button').count() == (9 if enabled else 0)
                if enabled:
                    button = page.locator('.code-tools button').first
                    assert button.inner_text() == ('Copy' if locale == 'en' else 'Copiar')
                    button.press('Enter')
                    assert page.evaluate('window.saved') == page.locator('pre code').first.text_content()
                    assert page.locator('[role=status]').first.inner_text() == ('Copied' if locale == 'en' else 'Copiado')
                    page.evaluate('window.deny = true')
                    button.press('Space')
                    assert 'manual' in page.locator('[role=status]').first.inner_text()
                    page.evaluate('window.deny = false')
            if name == 'webp':
                assert page.locator('figure img').evaluate('n=>n.naturalWidth === 1280 && n.naturalHeight === 720')
            for width in WIDTHS:
                page.set_viewport_size({'width': width, 'height': 840})
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (locale, enabled, name, width)
                assert page.locator('.post-body').evaluate('n=>getComputedStyle(n).fontSize') == '24px'
                if name == 'svg':
                    svg = page.locator('figure svg')
                    assert svg.get_attribute('viewBox') == '0 0 600 180'
                    rect = svg.bounding_box()
                    assert abs(rect['height'] - rect['width'] * .3) < 1, rect
                    assert page.locator('p svg').bounding_box()['width'] == 16
                if name in ('python', 'table'):
                    box = page.locator('pre' if name == 'python' else 'table').first
                    assert box.evaluate('n=>n.scrollWidth>n.clientWidth && getComputedStyle(n).overflowX==="auto"')
    assert not requests
    page.goto(f'{ORIGIN}/python.en.html')
    check_chevron(page, '.related summary')
    assert page.locator('.related > a').is_visible()
    if enabled:
        page.locator('.related li').nth(2).wait_for()
        assert page.locator('.related li a').evaluate_all('links=>links.map(a=>a.pathname)') == ['/one', '/two', '/three']
        assert not page.locator('.related img,.related [onclick]').count()
        for _ in range(2):
            page.locator('.related summary').press('Space')
        assert len(requests) == 1
        page.reload()
        page.locator('.related summary').press('Enter')
        page.locator('.related[data-requested] ul:not([aria-busy])').wait_for(state='attached')
        assert page.locator('.related > a').is_visible() and not page.locator('.related li').count()
        assert len(requests) == 2
    else:
        assert not requests
    page.emulate_media(media='print')
    assert not page.locator('.code-tools:visible,.related:visible').count()
    assert page.locator('pre').first.evaluate('n=>getComputedStyle(n).whiteSpace') == 'pre-wrap'
    page.emulate_media(media='screen')
    page.goto(f'{ORIGIN}/index.html')
    check_chevron(page, '.topic-menu summary')
    assert page.locator('.search-disclosure summary').evaluate(
        "s => getComputedStyle(s, '::before').content === 'none'")
    assert page.locator('.opening-cards img').count() == 1
    assert page.locator('#postlist .post-card').count() == 8
    assert not page.locator('#postlist img').count()
    page.goto(f'{ORIGIN}/short-home.html')
    if enabled:
        page.locator('.post-card').nth(9).wait_for()
    assert page.locator('.post-card').count() == (10 if enabled else 2)
    assert page.locator('.pager a').is_visible()
    assert not page.locator('#postlist img').count()
    if enabled and os.environ.get('AXE_CORE'):
        # Test-only injection. The shipped XML and the generated preview never load axe.
        axe = Path(os.environ['AXE_CORE']).read_text(encoding='utf-8')
        page.set_viewport_size({'width': 320, 'height': 840})
        for name in ['index', 'contact', 'stress'] + [case + '.en' for case in CASES]:
            page.goto(f'{ORIGIN}/{name}.html')
            if name == 'series.en':
                for selector in ('.balaio-solution summary', '.post-toc summary'):
                    page.locator(selector).press('Enter')
            page.add_script_tag(content=axe)
            violations = page.evaluate("""async () => (await axe.run({runOnly:{
              type:'tag', values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']
            }})).violations.map(v=>[v.id, v.nodes.map(n=>n.target)])""")
            assert not violations, (name, violations)
        print('axe-core: 13 previews checked.')
    assert not errors, errors
    context.close()


def check_adsense(browser):
    theme = ET.parse(PREVIEW.parent / 'theme/balaio.xml')
    skin = theme.find('.//{http://www.google.com/2005/gml/b}skin')
    code = theme.find(".//{http://www.w3.org/1999/xhtml}script[@id='balaio-adsense']").text
    css = skin.text
    paragraph = '<p>' + 'Palavras para testar uma passagem de texto. ' * 18 + '</p>'
    article = '<article class="article"><div class="post-body" itemprop="articleBody">{}</div></article>'
    card = '<article class="post-card">Post</article>'
    home = '<div id="postlist">' + card * 4 + '</div>'
    config = ('data-ad-label="Anúncios" data-publisher="ca-pub-0000000000000000" '
              'data-home-slot="0000000001" data-start-slot="0000000002" '
              'data-middle-slot="0000000003" data-end-slot="0000000004"')

    context = browser.new_context(viewport={'width': 320, 'height': 800})
    requests, errors = [], []
    def serve(route):
        if '/pagead/js/adsbygoogle.js?' in route.request.url:
            requests.append(route.request.url)
            route.fulfill(content_type='text/javascript', body='window.adLoaderRan = true;')
        else:
            route.abort()

    context.route('**/*', serve)
    page = context.new_page()
    page.on('pageerror', lambda error: errors.append(str(error)))

    def render(content, kind='article', options=config):
        page.set_content(f'<style>{css}</style>{content}'
                         f'<script {options} data-page="{kind}">{code}</script>')

    render(article.format(paragraph * 8))
    page.wait_for_function('window.adLoaderRan === true')
    assert page.locator('.article > .balaio-ad').count() == 2
    assert page.locator('.post-body > p + .balaio-ad + p').count() == 1
    assert page.locator('.post-body > p').count() == 8
    assert page.get_by_role('complementary', name='Anúncios').count() == 3
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    for slot in page.locator('.balaio-ad').all():
        slot.scroll_into_view_if_needed()
    page.wait_for_function("document.querySelectorAll('.balaio-ad ins.adsbygoogle').length === 3")
    assert len(requests) == 1
    page.emulate_media(media='print')
    assert not page.locator('.balaio-ad:visible').count()
    page.emulate_media(media='screen')

    # Use a fresh document for each case to clear the simulated Google loader.
    context.route(ORIGIN + '/ads-test', lambda route: route.fulfill(
        content_type='text/html', body='<!doctype html><title>AdSense fixture</title>'))
    for content, kind, options, count in (
        (article.format(paragraph * 2), 'article', config, 1),
        (article.format(paragraph), 'article', config, 0),
        (article.format('<div>' + paragraph * 8 + '</div>'), 'article', config, 2),
        (article.format(paragraph * 8 + '<span class="balaio-no-ads"></span>'), 'article', config, 0),
        (article.format(paragraph * 8), 'article', config.replace('ca-pub-0000000000000000', ''), 0),
        (article.format(paragraph * 8), 'static', config, 0),
        (article.format(paragraph * 8) + '<ins class="adsbygoogle"></ins>', 'article', config, 0),
        (home, 'home', config, 1),
        (home.replace(card * 4, card * 3), 'home', config, 0),
    ):
        page.goto(ORIGIN + '/ads-test')
        render(content, kind, options)
        assert page.locator('.balaio-ad').count() == count, (kind, count)
        if kind == 'home' and count:
            assert page.locator('#postlist > .post-card:nth-child(3) + .balaio-ad + .post-card').count() == 1

    page.goto(ORIGIN + '/ads-test')
    render('<div id="postlist"></div><script id="home-continuation"></script>', 'home')
    page.locator('#postlist').evaluate('(list, markup) => list.insertAdjacentHTML("beforeend", markup)', card * 5)
    assert page.locator('#postlist > .post-card:nth-child(3) + .balaio-ad + .post-card').count() == 1
    assert not errors, errors
    context.close()
    print('AdSense: placement, short posts, opt-out, one loader and continuation passed with a mocked provider.')


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        for enabled in (False, True):
            exercise(browser, enabled)
        print(f'Chromium {browser.version}: {len(CASES) * len(WIDTHS) * 4} reading cases passed.')
        check_adsense(browser)
        browser.close()
