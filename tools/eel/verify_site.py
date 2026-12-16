"""Check the built MkDocs site for the GEO-01 launch. Run from repository root."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import argparse, json, xml.etree.ElementTree as ET

BASE='https://pyextrusion.com/'
LIC='https://creativecommons.org/licenses/by/4.0/'
PAGES={'en':{'home':'engineering-library/','article':'engineering-library/geo-01-en/','pdf':'engineering-library/pdf/GEO-01-EN.pdf'},'es':{'home':'engineering-library/es/','article':'engineering-library/geo-01-es/','pdf':'engineering-library/pdf/GEO-01-ES.pdf'}}

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True); self.links=[]; self.images=[]; self.math=0; self.html_lang=None; self.canonical=None; self.alternates={}; self.licence=False; self.robots=[]; self.nav_depth=0; self.nav_hrefs=[]; self.article_schema=False; self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html': self.html_lang=a.get('lang')
        elif tag=='link':
            if a.get('rel')=='canonical': self.canonical=a.get('href')
            elif a.get('rel')=='alternate' and a.get('hreflang'): self.alternates[a['hreflang']]=a.get('href')
            elif a.get('rel')=='license' and a.get('href')==LIC: self.licence=True
        elif tag=='meta' and a.get('name')=='robots': self.robots.append(a.get('content',''))
        elif tag=='div' and 'arithmatex' in a.get('class','').split(): self.math+=1
        elif tag=='img': self.images.append(a.get('src',''))
        elif tag=='nav': self.nav_depth+=1
        elif tag=='a' and 'href' in a:
            self.links.append(a['href'])
            if self.nav_depth: self.nav_hrefs.append(a['href'])
    def handle_endtag(self,tag):
        if tag=='nav': self.nav_depth=max(0,self.nav_depth-1)

def target(href, path, site):
    u=urlparse(href)
    if u.scheme or u.netloc or not u.path: return None
    loc=site/unquote(u.path.lstrip('/')) if u.path.startswith('/') else path.parent/unquote(u.path)
    loc=loc.resolve()
    return loc/'index.html' if loc.is_dir() else loc

def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--site',type=Path,default=Path('site')); parser.add_argument('--release',action='store_true',help='Require no preview noindex flag.'); args=parser.parse_args(); site=args.site.resolve(); sitemap=ET.parse(site/'sitemap.xml'); urls={x.text for x in sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}; search=json.loads((site/'search/search_index.json').read_text(encoding='utf-8')); search_locations={e['location'].split('#')[0] for e in search['docs']}
    for lang, paths in PAGES.items():
        opposite=PAGES['es' if lang=='en' else 'en']
        for kind in ('home','article'):
            rel=paths[kind]; f=site/rel/'index.html'; p=Page(f)
            assert p.html_lang==lang,(rel,'language',p.html_lang)
            assert p.canonical==BASE+rel,(rel,'canonical',p.canonical)
            assert p.alternates=={'en':BASE+PAGES['en'][kind],'es':BASE+PAGES['es'][kind],'x-default':BASE+PAGES['en'][kind]},(rel,'alternates',p.alternates)
            assert (not any('noindex' in x for x in p.robots))==args.release,(rel,'preview index status',p.robots)
            for href in p.links:
                dst=target(href,f,site)
                if dst is not None: assert dst.is_file(),(rel,'broken link',href)
            for href in p.images:
                dst=target(href,f,site)
                if dst is not None: assert dst.is_file(),(rel,'broken image',href)
            assert any(target(h,f,site)==site/paths['article']/'index.html' for h in p.links),(rel,'own language article')
            assert any(target(h,f,site)==site/opposite[kind]/'index.html' for h in p.links),(rel,'language switch')
            assert BASE+rel in urls,(rel,'sitemap')
            if kind=='article':
                assert p.math==4,(rel,'display equations',p.math)
                assert sum(f'GEO-01-{lang.upper()}-fig' in x for x in p.images)==2,(rel,'figures')
                assert p.licence,(rel,'licence')
                assert any(target(h,f,site)==site/paths['pdf'] for h in p.links),(rel,'PDF link')
                assert (site/paths['pdf']).is_file(),(rel,'PDF')
                assert rel in search_locations,(rel,'search index')
            assert not any(b in h.lower() for h in p.links for b in ('kin-02','thm-01','geo-02','geo-03','rhe-01','rhe-03','mec-01','mec-04','kin-01')),(rel,'unexpected EEL link')
        print(f'{lang.upper()}: library and article passed structural checks')
    actual={p.relative_to(site).as_posix() for p in (site/'engineering-library').rglob('index.html')}
    assert actual=={v[k]+'index.html' for v in PAGES.values() for k in ('home','article')},actual
    print('GEO-01 launch site: OK. Browser and actual MathJax rendering still require visual testing.')

if __name__=='__main__': main()
