#!/usr/bin/env bash
# Make .txt next to each saved source: pdftotext -layout for PDFs; tag-strip for HTML (as used in this run).
set -euo pipefail
cd "$(dirname "$0")/../sources"
for f in *.pdf; do pdftotext -layout "$f" 2>/dev/null; done
for f in *.html; do python3 - "$f" <<'PY'
import sys,re,html
f=sys.argv[1]; t=open(f,errors='ignore').read()
t=re.sub(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>','',t)
t=re.sub(r'<br\s*/?>|</(p|div|li|h\d|tr|td|th)>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>','',t))
open(f[:-5]+'.txt','w').write(re.sub(r'\n\s*\n+','\n\n',t))
PY
done
