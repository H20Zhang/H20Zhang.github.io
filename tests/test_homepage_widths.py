"""Check the built homepage and Publications navigation at phone, tablet and desktop widths in Chrome."""
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

SITE = Path(__file__).resolve().parents[1] / "_site"
CHROME = shutil.which("google-chrome") or shutil.which("chromium")


@unittest.skipUnless(CHROME, "Chrome is needed to measure layout")
class HomepageWidths(unittest.TestCase):
    def local_page(self, path):
        source = (SITE / path).read_text()
        # Use the compiled local styles, without running site scripts or fetching remote assets.
        # Decode each file like a separate stylesheet. A UTF-8 BOM retained before
        # :root in a concatenated style block makes the entire token rule miss.
        styles = []
        for href in re.findall(r'href="/(assets/[^"?]+\.css)', source):
            stylesheet = SITE / href
            if stylesheet.is_file():
                styles.append("<style>" + stylesheet.read_text(encoding="utf-8-sig") + "</style>")
        body = re.search(r'<body\b.*?</body>', source, re.S).group()
        body = re.sub(r'<script\b.*?</script>', '', body, flags=re.S)
        return """<!doctype html><meta charset="utf-8">
        <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
        """ + "".join(styles) + body

    def test_alignment(self):
        widths = (320, 360, 375, 390, 393, 414, 430, 600, 768, 991, 992, 1024, 1160,
                  1280, 1319, 1320, 1366, 1440, 1600, 1920)
        pages = (
            ("/", "index.html", widths),
            ("/publications/", "publications/index.html", (390, 1024, 1319, 1320, 1440)),
        )
        frames = []
        for route, path, sizes in pages:
            page = html.escape(self.local_page(path))
            frames.extend(f'<iframe data-route="{route}" width="{w}" height="950" srcdoc="{page}"></iframe>'
                          for w in sizes)
        check = """
        <script>
        window.onload = () => {
          const results = Array.from(document.querySelectorAll('iframe'), frame => {
            const doc = frame.contentDocument;
            const rect = s => doc.querySelector(s).getBoundingClientRect();
            const route = frame.dataset.route;
            const heading = route === '/' ? '.about-hero' : '.post-title';
            const hero = rect(heading);
            const errors = [];
            const rail = rect('#navbar');
            const navLinks = Array.from(doc.querySelectorAll('#navbar .nav-link'));
            const icon = rect('#navbar .nav-icon');
            const style = el => doc.defaultView.getComputedStyle(el);
            const family = style(doc.body).fontFamily;
            if (!family.includes('-apple-system') || !family.includes('system-ui'))
              errors.push('system font fallback: ' + family + ' (configured: ' +
                          style(doc.documentElement).getPropertyValue('--global-body-font').trim() + ')');
            for (const el of doc.querySelectorAll('.post-title, .about-intro p, .about-section-label, #navbar .nav-link, .publications .title')) {
              if (style(el).fontFamily !== family) errors.push('unexpected font: ' + el.className);
            }
            const label = link => link.querySelector('.nav-label');
            const visible = link => style(label(link)).opacity === '1';
            const desktop = Number(frame.width) >= 992;
            const menu = doc.getElementById('navbarNav');
            if (!desktop) menu.classList.add('show');
            const active = doc.querySelector('#navbar .nav-item.active > .nav-link');
            if (active.getAttribute('href') !== route || doc.querySelectorAll('#navbar .nav-item.active').length !== 1)
              errors.push('wrong active page');
            const marker = doc.defaultView.getComputedStyle(active, '::before');
            for (const el of [doc.body, menu, active, label(active), doc.querySelector(heading)]) {
              if (style(el).transitionDuration !== '0s') errors.push('unexpected transition: ' + el.className);
            }
            const box = active.getBoundingClientRect();
            const markLeft = box.left + parseFloat(marker.left);
            const activeIcon = active.querySelector('.nav-icon').getBoundingClientRect();
            const content = activeIcon.width ? activeIcon : label(active).getBoundingClientRect();
            if (marker.width !== '2px' || marker.height !== style(doc.documentElement).fontSize ||
                marker.backgroundColor !== style(active).color || style(active).backgroundColor !== 'rgba(0, 0, 0, 0)' ||
                markLeft < 0 || markLeft + 2 >= content.left ||
                Math.abs(parseFloat(marker.top) + parseFloat(marker.height) / 2 - box.height / 2) > 1)
              errors.push('active navigation marker');
            if (!desktop) menu.classList.remove('show');
            if (desktop) {
              const main = rect('.site-shell-main');
              const touch = doc.defaultView.matchMedia('(hover: none) and (pointer: coarse)').matches;
              const textMode = Number(frame.width) >= 1320 || touch;
              if (Math.abs(rect('#progress').left - main.left) > 1 || rail.right > hero.left)
                errors.push('sidebar offset');
              if (style(doc.querySelector('#navbar')).backgroundColor !== 'rgba(0, 0, 0, 0)')
                errors.push('sidebar background');
              if (textMode ? icon.width !== 0 : icon.width < 16 || icon.right > rail.right)
                errors.push('sidebar icon');
              for (const link of navLinks) {
                const name = label(link).textContent;
                const target = link.getBoundingClientRect();
                if (target.height < 44 || target.width < 44 || visible(link) !== textMode)
                  errors.push('navigation target: ' + name);
                link.focus({preventScroll: true});
                const hint = label(link).getBoundingClientRect();
                if (!visible(link) || (!textMode && navLinks.some(other => other !== link && visible(other))))
                  errors.push('label isolation: ' + name);
                if (hint.left < rail.left || hint.right > rail.right || hint.right >= hero.left)
                  errors.push('clipped label: ' + name + ' (' + hint.right + ' > ' + Math.min(rail.right, hero.left) + ')');
                const after = rect(heading);
                if (Math.abs(after.left - hero.left) > 1 || Math.abs(after.width - hero.width) > 1 ||
                    Math.abs(rect('#navbar').width - rail.width) > 1)
                  errors.push('navigation reflow: ' + name);
                link.blur();
                if (visible(link) !== textMode) errors.push('label after blur: ' + name);
              }
            } else if (rect('#navbar .navbar-toggler').width === 0 || icon.width > 0 || !visible(navLinks[0])) {
              errors.push('compact navigation');
            }
            if (route !== '/') return [route, frame.width, marker.width, marker.height, errors];
            const photo = rect('.about-hero-profile img');
            const name = rect('.about-name');
            const chinese = rect('.about-chinese-name');
            const chineseFont = style(doc.querySelector('.about-chinese-name')).fontFamily;
            if (!chineseFont.includes('PingFang SC')) errors.push('Chinese name font: ' + chineseFont);
            const links = Array.from(doc.querySelectorAll('.about-hero-links a'),
                                     a => Math.round(a.getBoundingClientRect().top));
            if (chinese.right > photo.left || chinese.bottom > name.bottom + 1 ||
                name.height > 1.5 * parseFloat(doc.defaultView.getComputedStyle(doc.querySelector('.about-name')).fontSize))
              errors.push('name alignment');
            const contact = rect('.about-hero-connect');
            const mobile = Number(frame.width) < 768;
            const left = Number(frame.width) >= 1160 ? hero.left + hero.width * .25 : hero.left;
            for (const el of doc.querySelectorAll('.about-section-content,.about-research-grid,.featured-papers,.news')) {
              const r = el.getBoundingClientRect();
              const expectedLeft = el.closest('.about-publications') ? hero.left : left;
              if (Math.abs(r.left - expectedLeft)>1 || Math.abs(r.right - hero.right)>1) errors.push(el.className);
            }
            const areas = Array.from(doc.querySelectorAll('.about-research-area'), el => el.getBoundingClientRect());
            const grid = rect('.about-research-grid');
            const cols = mobile ? 1 : 2;
            if (areas.length !== 6) errors.push('research area count');
            areas.forEach((area, i) => {
              const start = areas[i - i % cols];
              if (Math.abs(area.top - start.top) > 1 ||
                  (i % cols === 0 && Math.abs(area.left - grid.left) > 1) ||
                  (i % cols === cols - 1 && Math.abs(area.right - grid.right) > 1) ||
                  (i % cols === 1 && area.left <= start.right) ||
                  (i >= cols && area.top < areas[i - cols].bottom))
                errors.push('research grid ' + i);
            });
            for (const el of doc.querySelectorAll('.about-section-label')) {
              if (Math.abs(el.getBoundingClientRect().left - hero.left)>1) errors.push('heading');
            }
            if (Math.abs(contact.left - hero.left)>1 ||
                Math.abs(rect('.about-hero-connect p:last-child').left - left)>1 ||
                contact.top < rect('.about-hero-links').bottom ||
                Math.abs(contact.right - hero.right)>1 || contact.top < photo.bottom) errors.push('contact');
            if (Math.abs(photo.right - hero.right)>1) errors.push('photo');
            if (mobile) {
              // Measure actual line endings, including inline links and emphasis.
              for (const p of doc.querySelectorAll('.about-intro p, .about-systems-list p, .featured-paper-summary p, #current-focus + div > p:not(:last-child)')) {
                const range = doc.createRange();
                range.selectNodeContents(p);
                const lines = [];
                for (const r of range.getClientRects()) {
                  if (r.width < 1) continue;
                  const y = (r.top + r.bottom) / 2;
                  const line = lines.find(l => Math.abs(l.y - y) < 6);
                  if (line) line.end = Math.max(line.end, r.right);
                  else lines.push({y, end: r.right});
                }
                const right = p.getBoundingClientRect().right;
                if (lines.length && lines[lines.length - 1].end > right + 1)
                  errors.push('end overflow: ' + p.textContent.slice(0, 25));
                if (lines.slice(0, -1).some(l => right - l.end > 3))
                  errors.push('short line: ' + p.textContent.slice(0, 25));
              }
              for (const node of doc.querySelectorAll('.about-intro, .about-intro p, .about-hero-links, .about-hero-connect p, .about-section-content > p, .featured-paper-summary')) {
                const r = node.getBoundingClientRect();
                if (Math.abs(r.left - hero.left) > 1 || Math.abs(r.right - hero.right) > 1)
                  errors.push('narrow ' + (node.className || node.parentElement.className));
              }
            }
            const linkRows = new Set(links).size;
            if (links.length !== 4 || !(linkRows === 1 || (links[0] === links[1] && links[2] === links[3])))
              errors.push('uneven link rows');
            if (frame.width <= 575 && linkRows !== 2) errors.push('phone link rows');
            const tagline = rect('.about-tagline');
            if (mobile ? tagline.height !== 0 :
                (!tagline.height || tagline.top < photo.bottom || tagline.bottom > contact.top ||
                 Math.abs(tagline.left - photo.left) > 1 || Math.abs(tagline.right - photo.right) > 1))
              errors.push('tagline');
            if (doc.documentElement.scrollWidth > doc.documentElement.clientWidth) errors.push('overflow');
            return [route, frame.width, Math.round(hero.left), Math.round(hero.right), errors];
          });
          document.body.textContent = JSON.stringify(results);
        };
        </script>"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "layout.html"
            path.write_text("<!doctype html><body>" + ''.join(frames) + check)
            dom = subprocess.check_output([CHROME, "--headless", "--disable-gpu", "--dump-dom",
                                           f"--user-data-dir={tmp}/profile", path.as_uri()],
                                          text=True, timeout=45, stderr=subprocess.PIPE)
        rows = json.loads(re.search(r'<body>(\[.*?\])</body>', dom, re.S).group(1))
        print("Viewport checks:", rows)
        self.assertEqual(len(rows), len(frames))
        for route, width, _, _, errors in rows:
            self.assertFalse(errors, (route, width, errors))
