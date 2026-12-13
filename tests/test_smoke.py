import json
import unittest
import xml.etree.ElementTree as ElementTree
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAIS = ROOT / "rais"


class SiteSmokeTests(unittest.TestCase):
    def test_landing_has_seo_contract(self):
        html = (RAIS / "index.html").read_text(encoding="utf-8")
        for marker in (
            'name="description"',
            'rel="canonical"',
            'application/ld+json',
            'https://www.bantubetangola.com/',
        ):
            self.assertIn(marker, html)
        self.assertNotIn('href="#"', html)

    def test_blog_has_publisher_marker(self):
        blog = (RAIS / "blog.html").read_text(encoding="utf-8")
        self.assertIn('id="blog-posts"', blog)
        self.assertIn('rel="canonical"', blog)

    def test_crawling_files_are_valid(self):
        ElementTree.parse(RAIS / "sitemap.xml")
        robots = (RAIS / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://www.bantubetangola.com/sitemap.xml", robots)

    def test_vercel_routes_are_present(self):
        config = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        redirects = config["redirects"]
        rewrites = config["rewrites"]
        self.assertTrue(any(item.get("permanent") and item.get("destination", "").startswith("https://www.bantubetangola.com") for item in redirects))
        destinations = {item["destination"] for item in rewrites}
        self.assertIn("/rais/index.html", destinations)
        self.assertIn("/rais/blog.html", destinations)
        self.assertIn("/rais/sitemap.xml", destinations)

    def test_prize_experience_has_two_minute_expiry_notice(self):
        html = (RAIS / "index.html").read_text(encoding="utf-8")
        registration_href = (
            "https://snugo.bemobtrcks.com/go/0c631f9d-8d72-4ca3-8199-e60f2645c45d"
            "?bid=[bid]&amp;clickid=[clickid]&amp;campaignid=[campaignid]"
            "&amp;campaignname=[campaignname]&amp;siteid=[siteid]&amp;category=[category]"
            "&amp;connection=[connection]&amp;os=[operatingsystem]&amp;device=[device]"
            "&amp;browser=[browser]&amp;country=[cc]&amp;language=[language]"
        )
        for marker in (
            'id="prize-modal"',
            'id="prize-wheel"',
            'id="prize-spin"',
            'id="prize-register"',
            'id="bonus-expiry-alert"',
            'id="bonus-expiry-countdown"',
            'O bónus do 1.º depósito está prestes a expirar.',
            'O prazo começa quando a oferta é revelada.',
            'Date.now() + 2 * 60 * 1000',
            'Jogue com responsabilidade',
            'prefers-reduced-motion',
            'Descubra o seu bónus hoje',
            'Até 50.000 Kz',
            'Ativar Minha Oferta',
        ):
            self.assertIn(marker, html)
        self.assertEqual(html.count(f'href="{registration_href}"'), 8)
        self.assertEqual(html.count('href="https://bantubet.co.ao/affiliates/?btag=2389446_l374664"'), 1)
        self.assertNotIn("https://sshortly1.com/registo.bantubet.co.ao", html)


if __name__ == "__main__":
    unittest.main()
