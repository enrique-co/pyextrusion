from pathlib import Path
import argparse, re, subprocess, tempfile, yaml

ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/'docs/engineering-library'
TEMPLATE=Path(__file__).with_name('pdf-template.tex')

def main():
    p=argparse.ArgumentParser(description="Generate EEL PDFs from the MkDocs master Markdown")
    p.add_argument('--release',action='store_true')
    args=p.parse_args()
    output=SRC/'pdf'; output.mkdir(exist_ok=True)
    for lang in ('en','es'):
        f=SRC/f'geo-01-{lang}.md'
        _, raw, body=f.read_text(encoding='utf-8').split('---\n',2)
        m=yaml.safe_load(raw); es=lang=='es'
        if m.get('license') != 'https://creativecommons.org/licenses/by/4.0/' or m.get('license_name') != 'CC BY 4.0':
            p.error(f'{f.name}: missing approved editorial licence')
        m.update(preview_label='' if args.release else ('VISTA PREVIA · NO PUBLICAR' if es else 'PREVIEW · NOT FOR PUBLICATION'), article_type='NOTA TÉCNICA' if es else 'ENGINEERING NOTE', end_note='Texto e ilustraciones propias; las obras de terceros citadas conservan sus derechos.' if es else 'Original text and illustrations; third-party works cited retain their rights.')
        if args.release:
            m['canonical_article']='https://pyextrusion.com/'+m['eel_article_path']
        # Avoid unbreakable DOI link labels in the PDF, preserving their printed text.
        body=re.sub(r'DOI: \[([^\]]+)\]\(https://doi.org/[^)]+\)', lambda q: r'DOI: \href{https://doi.org/'+q[1]+r'}{\nolinkurl{'+q[1]+'}}',body)
        with tempfile.TemporaryDirectory() as tmp:
            inp=Path(tmp)/'article.md';inp.write_text('---\n'+yaml.safe_dump(m,allow_unicode=True,sort_keys=False)+'---\n\n'+body,encoding='utf-8')
            subprocess.run(['pandoc',str(inp),'-f','markdown-smart+raw_tex','--shift-heading-level-by=-1','--pdf-engine=xelatex','--template',str(TEMPLATE),'--resource-path',str(SRC),'-o',str(output/f'GEO-01-{lang.upper()}.pdf')],cwd=SRC,check=True)
if __name__=='__main__': main()
