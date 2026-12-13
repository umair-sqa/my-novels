from pathlib import Path
import re, hashlib, subprocess
p = Path('/workspace/worldbuilding/wolfgod/chapters/ch06_v1.md')
s = p.read_text(encoding='utf-8')
body = '\n'.join(s.splitlines()[1:])
paras = [x for x in re.split(r'\n\s*\n', body) if x.strip() and x.strip() != '---']
banned = ['level', 'rank', 'aura', 'Sovereign', 'Peak', 'tribute', 'god', 'Demi-God', 'Warden', 'Planetary', 'Moon-Walker', 'Order', 'Chaos', 'Sedge', 'Thorn', 'Old Brand', 'Crag-kin', 'crag-folk', 'keepers', 'shrine']
banned_hits = {w: len(re.findall(r'(?i)(?<![\w-])' + re.escape(w) + r'(?![\w-])', body)) for w in banned}
banned_hits = {w:n for w,n in banned_hits.items() if n}
ordinals = re.findall(r'(?i)\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)\s+(?:step|skin)\b', body)
simile_lines = [(i,l.strip()) for i,l in enumerate(body.splitlines(),1) if re.search(r'\b(like|as if|as though)\b',l,re.I)]
not_pairs = re.findall(r'(?i)(?:^|[.!?]\s+)not\s+[^.!?]+[.!?]\s+not\s+',body)
print('body_wc_w:', subprocess.check_output(['wc','-w'], input=body.encode()).decode().split()[0])
print('sha256:', hashlib.sha256(p.read_bytes()).hexdigest())
print('did not + didn\'t:', len(re.findall(r"\bdid not\b|\bdidn[’']t\b", body, re.I)))
print('the way:', len(re.findall(r'\bthe way\b', body, re.I)))
print('simile candidates:', len(simile_lines))
for line in simile_lines: print('  ', line)
print('em dashes:', body.count('—'))
print('paragraphs >70 words:', [(i+1,len(x.split())) for i,x in enumerate(paras) if len(x.split()) > 70])
print('banned lore terms:', banned_hits)
print('step/skin ordinals:', ordinals)
print('straight double quotes:', body.count('"'))
print('straight single quotes:', len(re.findall(r"(?<!\w)'|'(?!\w)", body)))
print('Not X. Not Y. pairs:', len(not_pairs))
print('thick air phrases:', len(re.findall(r'(?i)\bair\b[^.\n]*\bthick\b|\bthick\b[^.\n]*\bair\b',body)))
print('title:', s.splitlines()[0])
print('ending:', paras[-1])
