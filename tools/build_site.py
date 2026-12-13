"""Convert the Claude design-canvas DC component (project/Main.dc.html) into a
standalone static page (index.html) rendered with Preact + htm."""
import re, json, sys, os

src_path, out_path = sys.argv[1], sys.argv[2]
src = open(src_path, encoding='utf-8').read()

# ---- asset id -> repo path -------------------------------------------------
ASSETS = {
 "b9ee0580fe3f029fc519e631c22a2d91": "assets/images/profile.png",
 "fde0a81a445b81ccac5f96a26c4ee58d": "assets/images/about-rooftop.jpg",
 "7b58ebea456d9a7dcddd3e18aa3939fd": "assets/images/about-vaiv-building.jpg",
 "29a72704e7de7214d52a0f31a10be69d": "assets/images/about-office.jpg",
 "d7837762acc28e0938211e669b45b13e": "assets/images/work-ai-report.png",
 "518b7ada864c943f30bd8b476d4c3d82": "assets/images/work-kcd-report.jpg",
 "e543a915eee2070c3f7642ef2168724b": "assets/images/work-samsung-workbench.png",
 "5806f470c2ed407ee04c30080bf6d479": "assets/images/work-selectstar-redteaming.jpg",
 "9069a08d81954f58240a925682dc8589": "assets/images/side-forward-fellowship.jpg",
 "1c428f335db0c353be56fea6ba852cef": "assets/images/side-ai-mentoring.jpg",
 "57774cef9125d485b001397ebb220eee": "assets/images/words-leeho.jpg",
 "33b35740e99d331b3ea0a7ca71848b2b": "assets/images/words-kimsungjin.jpg",
 "2566242c1cdcdeccbf5ef7d5bc98ff0f": "assets/images/words-kimnahyun.jpg",
 "c16aadd8aabf53c951c8528128136b57": "assets/images/words-limhanbin.jpg",
 "cf2a6226b7b200149d72afabfbdecee9": "assets/fonts/YKGreenForest-Bold.ttf",
 "91fdec0a5805e14cd7eed5caf96ec070": "assets/fonts/YKGreenForest-Medium.ttf",
 "686f5e67876e55dabb2962ba26b9d918": "assets/fonts/YKGreenForest-Light.ttf",
}
# Mongtori is registered but unused and not redistributable: drop its @font-face rules
src = re.sub(r"@font-face\{font-family:'Griun Mongtori';[^}]*\}\n?", "", src)
def blob(m):
    i = m.group(1)
    if i not in ASSETS:
        sys.exit(f"unmapped asset {i}")
    return ASSETS[i]
src = re.sub(r"/_blob/([0-9a-f]{32})", blob, src)

# ---- split the file ---------------------------------------------------------
xdc = src[src.index('<x-dc>') + 6: src.index('</x-dc>')]
heads = re.findall(r'<helmet>(.*?)</helmet>', xdc, re.S)
body = re.sub(r'<helmet>.*?</helmet>', '', xdc, flags=re.S)
body = re.sub(r'<!--.*?-->', '', body, flags=re.S).strip()
m = re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>', src, re.S)
script = m.group(1)
props = json.loads(re.search(r"data-props='([^']*)'", src).group(1))
accent = props['accent']['default']

# ---- template -> htm ---------------------------------------------------------
body = body.replace('&quot;', "'").replace('&nbsp;', ' ').replace('&amp;', '&')
body = re.sub(r'<(br|hr|img|input)\b([^>]*?)\s*/?>', lambda m: f'<{m.group(1)}{m.group(2)} />', body)
body = re.sub(r'\s+hint-[a-z-]+="[^"]*"', '', body)

def esc(s):  # static text inside a JS template literal
    return s.replace('\\', '\\\\').replace('`', '\\`').replace('${', '$\\{')

def expr(path, scope):
    path = path.strip()
    parts = path.split('.')
    if not all(re.fullmatch(r'[A-Za-z_$][\w$]*', p) for p in parts):
        sys.exit(f"unsupported hole {{{{{path}}}}}")
    root = parts[0] if parts[0] in scope else 'v?.' + parts[0]
    return root + ''.join('?.' + p for p in parts[1:])

TOK = re.compile(r'<sc-for\s+list="\{\{([^}]*)\}\}"\s+as="([^"]+)"\s*>|</sc-for>|<sc-if\s+value="\{\{([^}]*)\}\}"\s*>|</sc-if>|(\w[\w:-]*)="\{\{([^}]*)\}\}"|\{\{([^}]*)\}\}')
out, scope, stack, pos = [], [], [], 0
for t in TOK.finditer(body):
    out.append(esc(body[pos:t.start()])); pos = t.end()
    if t.group(1) is not None:
        var = t.group(2)
        # $index is the loop position, as in the design canvas runtime
        out.append('${(' + expr(t.group(1), scope) + ' || []).map((' + var + ', $index) => html`')
        scope.append(var); scope.append('$index'); stack.append('for')
    elif t.group(0) == '</sc-for>':
        assert stack.pop() == 'for'; scope.pop(); scope.pop(); out.append('`)}')
    elif t.group(3) is not None:
        out.append('${' + expr(t.group(3), scope) + ' ? html`'); stack.append('if')
    elif t.group(0) == '</sc-if>':
        assert stack.pop() == 'if'; out.append('` : null}')
    elif t.group(4) is not None:   # attr="{{x}}": pass the value itself (functions, strings)
        out.append(t.group(4) + '=${' + expr(t.group(5), scope) + '}')
    else:                          # a hole in text or inside a longer attribute value
        out.append('${' + expr(t.group(6), scope) + '}')
out.append(esc(body[pos:]))
assert not stack and '{{' not in ''.join(o for o in out if not o.startswith('${'))
template = ''.join(out)

# ---- page --------------------------------------------------------------------
head_html = '\n'.join(h.strip() for h in heads)
page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>이예림 · Forward Deployed Engineer</title>
<meta name="description" content="기술과 사람을 잇는 FDE, 이예림의 포트폴리오">
<link rel="icon" href="assets/images/profile.png">
<style>*{{margin:0;padding:0}}html{{scroll-behavior:smooth}}body{{background:#F6F4EB;-webkit-font-smoothing:antialiased}}button{{font:inherit}}img{{max-width:100%}}</style>
{head_html}
</head>
<body>
<div id="app"></div>
<script type="module">
import {{ html, render, Component as PreactComponent }} from './vendor/preact-htm.module.js';

// Minimal stand-in for the design canvas runtime: same lifecycle and state API.
class DCLogic extends PreactComponent {{
  render() {{
    const v = this.renderVals();
    return html`{template}`;
  }}
}}
{script.strip()}

render(html`<${{Component}} accent=${{{json.dumps(accent)}}} />`, document.getElementById('app'));
</script>
</body>
</html>
'''
open(out_path, 'w', encoding='utf-8').write(page)
print('ok', len(page))
