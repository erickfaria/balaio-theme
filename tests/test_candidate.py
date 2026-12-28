"""Contract tests for the v2 layout and v1 Blog gadget. No Blogger runtime here."""
import re
import shutil
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_seo import audit
from reading_fixtures import CASES, bodies
from validate_theme import B, check_expression

H = "{http://www.w3.org/1999/xhtml}"
E = "{http://www.google.com/2005/gml/expr}"


class CandidateTests(unittest.TestCase):
    def themes(self):
        for path in sorted((ROOT / 'theme').glob('*.xml')):
            yield ET.parse(path).getroot()

    def test_native_and_supplementary_tags_do_not_overlap(self):
        for root in self.themes():
            head = root.find(H + 'head')
            self.assertEqual([i.get('name') for i in head.iter(B + 'include')], ['all-head-content'])
            properties = {m.get('property') for m in head.iter(H + 'meta') if m.get('property')}
            self.assertEqual(properties, {'og:type', 'og:site_name', 'og:locale'})
            names = [m.get('name') for m in head.iter(H + 'meta')]
            self.assertNotIn('description', names)
            self.assertEqual(names.count('robots'), 1)
            robots = head.find(B + 'if[@cond=\'data:blog.pageType == "item" and not data:blog.isPrivateBlog\']/'
                               + H + 'meta')
            self.assertEqual(robots.attrib, {'name': 'robots', 'content': 'max-image-preview:large'})
            self.assertNotIn('data:post.', ET.tostring(head, encoding='unicode'))
            self.assertFalse(list(head.iter(H + 'script')))

    def test_cards_have_image_and_text_paths(self):
        for root in self.themes():
            head = root.find(H + 'head')
            card = next(n for n in head.iter(B + 'if') if 'featuredImage' in n.get('cond'))
            self.assertEqual([m.get('content') for m in card.findall(H + "meta[@name='twitter:card']")],
                             ['summary_large_image', 'summary'])
            self.assertEqual(card.find(H + "meta[@name='twitter:image']").get(E + 'content'),
                             'data:view.featuredImage')
            self.assertIsNotNone(card.find(B + 'else'))

    def test_canonical_articles_and_author_supplied_properties(self):
        for root in self.themes():
            block = root.find('.//' + B + "includable[@id='article']")
            for prop in ('url', 'mainEntityOfPage'):
                self.assertEqual(block.find('.//' + H + f"link[@itemprop='{prop}']").get(E+'href'),
                                 'data:blog.canonicalUrl')
            conditions = [n.get('cond') for n in root.iter(B + 'if')]
            for flag in ('datePublished', 'dateModified', 'description', 'image', 'collection-nav', 'series-nav'):
                self.assertTrue(any('not (' in c and f'body contains "{flag}"' in c for c in conditions))
            self.assertEqual(len(list(block.iter(H+'img'))), 0)

    def test_home_list_and_related_posts_do_not_request_thumbnails(self):
        for root in self.themes():
            loop = root.find('.//' + H + "div[@id='postlist']/" + B + "loop/" + B + "if")
            self.assertEqual(loop.get('cond'), 'data:blog.url != data:blog.homepageUrl')
            self.assertEqual(loop.find(B + 'include').get('name'), 'card')
            self.assertEqual(loop.find(B + 'elseif').get('cond'), 'data:index >= 2')
            self.assertEqual(loop.find(H + 'article/' + B + 'include').get('name'), 'cardCopy')
            copy = root.find('.//' + B + "includable[@id='cardCopy']")
            self.assertIsNone(copy.find('.//' + H + 'img'))
            for name in ('home-continuation', 'related-posts'):
                script = root.find('.//' + H + f"script[@id='{name}']")
                self.assertNotIn('post-image', script.text)

    def test_native_analytics_and_scoped_scripts(self):
        for root in self.themes():
            ga = root.findall('.//' + B + "if[@cond='data:blog.analyticsAccountNumber']/" +
                              B + "include[@name='google-analytics']")
            self.assertEqual(len(ga), 1)
            self.assertFalse([s for s in root.iter(H + 'script') if s.get('src')])
            block = root.find('.//' + B + "includable[@id='article']")
            self.assertIsNotNone(block.find('.//' + B + "if[@cond='data:post.labels']/" +
                                            B + "include[@name='relatedPosts']"))

    def test_adsense_stays_opt_in_and_outside_native_metadata(self):
        for root in self.themes():
            scopes = {node.get('var'): node for node in root.iter(B + 'with')}
            options = ['adsensePublisher', 'adsenseHomeSlot', 'adsenseStartSlot',
                       'adsenseMiddleSlot', 'adsenseEndSlot']
            for name in options:
                self.assertEqual(scopes[name].get('value'), '""')
            condition = scopes['adsenseEndSlot'].find(B + 'if')
            self.assertIn('not data:blog.isPrivateBlog', condition.get('cond'))
            self.assertNotIn('static_page', condition.get('cond'))
            self.assertEqual(condition.find(H + 'script').get('id'), 'balaio-adsense')

    @unittest.skipUnless(shutil.which('node'), 'Requires Node for JavaScript syntax')
    def test_scripts_survive_both_cdata_serializations(self):
        for path in (ROOT / 'theme').glob('*.xml'):
            xml = path.read_text()
            for script in ET.fromstring(xml).iter(H + 'script'):
                raw = re.search(r"<script id='" + script.get('id') + "'[^>]*>(.*?)</script>", xml, re.S)[1]
                for text in (script.text, raw):
                    subprocess.run(['node', '--check'], input=text, text=True, check=True)

    def test_auditor_reports_social_and_id_conflicts(self):
        report = audit('''<head><title>T</title><link rel="canonical" href="https://example.org/">
          <meta property="og:url" content="https://example.org/wrong">
          <meta property="og:title" content="A"><meta property="og:title" content="B">
          <meta name="twitter:image" content="/bad"><meta name="robots" content="max-image-preview:large">
          </head><h1 id="a">Title</h1><span id="a"></span>''', ['googlebot: max-image-preview:none'])
        self.assertEqual(len(report['errors']), 4)
        self.assertTrue(any('narrower' in w for w in report['warnings']))
        self.assertEqual(report['robots'][1]['content'], 'googlebot: max-image-preview:none')

    def test_expression_sanity(self):
        for bad in ('data:post.title and (', 'data:post..body', 'data:blog.url ? "bad"', 'unknown()'):
            with self.assertRaises(ValueError):
                check_expression(bad)

    def test_bilingual_content_contract(self):
        for locale in ('pt-BR', 'en'):
            posts = bodies(locale)
            self.assertEqual(set(posts), set(CASES))
            self.assertTrue(posts['svg'].startswith('<figure>'))
            self.assertEqual(posts['series'].count('class="post-toc"'), 1)
            self.assertNotIn('<img', posts['plain'])
            self.assertNotIn('<script', posts['python'])
            for content in posts.values():
                self.assertNotIn('<h1', content)
                self.assertNotIn('<script', content)
