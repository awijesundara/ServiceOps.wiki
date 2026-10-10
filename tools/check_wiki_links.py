"""Validate wiki pages, anchors, navigation, and locally stored asset links."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://github.com/awijesundara/ServiceOps/wiki/'
RAW = 'https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/'
LINK = re.compile(r'!?\[[^\]\n]*\]\(([^\s)]+)[^)]*\)')

def main():
    try:
        pages = {p.stem: p for p in ROOT.glob('*.md')}
        anchors = {}
        for name, p in pages.items():
            text = p.read_text()
            ids = set(re.findall(r'<a\s+id="([^"]+)"', text))
            for heading in re.findall(r'^#+\s+(.+)$', text, re.M):
                ids.add(re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-'))
            anchors[name] = ids
        problems = []
        count = 0
        for name, p in pages.items():
            prose = re.sub(r'```.*?```', '', p.read_text(), flags=re.S)
            prose = re.sub(r'`[^`\n]*`', '', prose)
            targets = LINK.findall(prose)
            targets += re.findall(r'(?:src|href)="([^\"]+)"', prose)
            targets += [x.split('|')[-1] for x in re.findall(r'\[\[([^\]]+)\]\]', prose)]
            for target in targets:
                if target.startswith(RAW):
                    asset = ROOT / unquote(target[len(RAW):].split('#')[0])
                    if not asset.is_file(): problems.append(f'{name}: missing asset {target}')
                    count += 1
                    continue
                if target.startswith(BASE): target = target[len(BASE):]
                elif re.match(r'[a-zA-Z]+:', target): continue
                path, _, anchor = target.partition('#')
                page = unquote(path).removesuffix('.md') or name
                if page in pages:
                    if anchor and unquote(anchor) not in anchors[page]:
                        problems.append(f'{name}: missing anchor {target}')
                elif not (ROOT / path).exists():
                    problems.append(f'{name}: missing page/file {target}')
                count += 1
        if problems:
            print('\n'.join(problems), file=sys.stderr)
            return 1
        print(f'{len(pages)} pages; {count} links, anchors and assets resolve.')
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f'Wiki validation failed: {exc}', file=sys.stderr)
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
