# Generates index.html: each option is an email-safe table (inline styles, PNG icons)
# shown as-is and copied to clipboard by its button.  Usage: python3 build.py
#
# Email-client constraints this works around:
# - Gmail/Outlook drop <style>, background on empty cells and (Gmail mobile) white-space:nowrap
#   -> inline styles, PNG bars, &nbsp; / non-breaking hyphens inside labels.
# - No media queries in pasted signatures -> columns are <table align="left"> blocks that
#   sit side by side on wide screens and stack on phones (works in Outlook desktop too).
import pathlib

OUT = pathlib.Path(__file__).with_name("index.html")
F = "font-family:Arial,Helvetica,sans-serif;"
TXT = "#334155"
T = 'cellpadding="0" cellspacing="0" border="0" role="presentation"'


def nb(s):
    """Non-breaking: spaces -> &nbsp;, hyphens -> non-breaking hyphen."""
    return s.replace(" ", "&nbsp;").replace("-", "&#8209;")


NAME_S, NAME_L = nb("Eduardo Morón Arce"), "Eduardo Daniel Morón Arce"
TITLE = nb("Software Engineer")
ROLE = f'{nb("Odoo &amp; Django")} · {nb("AI Automation")}'
LOC = nb("Santa Cruz, Bolivia")
WA = ("https://wa.me/59175063467", nb("+591 75063467"), "whatsapp", "WhatsApp")
MAIL = ("mailto:eduardo.moron.arce@gmail.com", "eduardo.moron.arce@gmail.com", "mail", "Email")
LI = ("https://linkedin.com/in/eduardo-moron", nb("in/eduardo-moron"), "linkedin", "LinkedIn")
GH = ("https://github.com/eduardomoarc", "eduardomoarc", "github", "GitHub")
PIN = (None, LOC, "map-pin", "Ubicación")
STACK = [("python", "Python"), ("odoo", "Odoo"), ("django", "Django"), ("postgresql", "PostgreSQL"),
         ("linux", "Linux"), ("sparkles", "AI Automation")]


def img(name, px, alt):
    return f'<img src="icons/{name}.png" width="{px}" height="{px}" alt="{alt}" title="{alt}" style="display:block;border:0;">'


def bar_h(h):
    return f'<img src="icons/bar-h.png" width="560" height="{h}" alt="" style="display:block;border:0;width:100%;max-width:560px;height:{h}px;">'


def text(s, size, color, extra=""):
    return f'<div style="{F}font-size:{size}px;line-height:{round(size * 1.3)}px;color:{color};white-space:nowrap;{extra}">{s}</div>'


def link(item, color):
    href, label = item[0], item[1]
    return label if href is None else f'<a href="{href}" style="color:{color};text-decoration:none;">{label}</a>'


def crow(items, variant="", px=16, size=14, color=TXT, gap=10, pad=4):
    """One contact line. Several items float side by side and wrap on narrow screens."""
    sfx = f"-{variant}" if variant else ""
    out = []
    for k, it in enumerate(items):
        last = k == len(items) - 1
        cell = (f'<td style="padding-right:{gap - 2}px;vertical-align:middle;">{img(it[2] + sfx, px, it[3])}</td>'
                f'<td style="{F}font-size:{size}px;line-height:{size + 4}px;color:{color};white-space:nowrap;vertical-align:middle;padding-right:{0 if last else gap * 2}px;">{link(it, color)}</td>')
        out.append(f'<table {T} align="left"><tr>{cell}</tr></table>')
    return f'<tr><td style="padding:{pad}px 0;">{"".join(out)}</td></tr>'


def rows(lines):
    return f'<table {T}>{"".join(lines)}</table>'


def badges(px=26, gap=8, align="center"):
    tds = "".join(f'<td style="padding:0 {gap // 2}px;">{img(n, px, a)}</td>' for n, a in STACK)
    return f'<table {T} align="{align}"><tr>{tds}</tr></table>'


def block(inner, align="left", width=None, style=""):
    """Floating column: side by side when there is room, stacked on narrow screens."""
    w = f' width="{width}"' if width else ""
    return f'<table {T} align="{align}"{w}><tr><td style="{style}">{inner}</td></tr></table>'


def topline():
    sp = '<tr><td height="12" style="height:12px;font-size:0;line-height:0;">&nbsp;</td></tr>'
    return sp + '<tr><td style="border-top:2px solid #d4d4d8;font-size:0;line-height:0;padding:0 0 12px;">&nbsp;</td></tr>'


def sig(sid, body, line=True):
    return (f'<table id="{sid}" {T} width="100%" style="border-collapse:collapse;max-width:560px;">'
            f'{topline() if line else ""}<tr><td>{body}</td></tr></table>')


def left_block(name_px, title_px, role_px, loc_px, badge_px, badge_gap, loc=True, role_pad="3px 0 10px"):
    parts = [text(NAME_S, name_px, "#0f172a", "font-weight:bold;"),
             text(TITLE, title_px, "#64748b", "padding-top:2px;")]
    if loc:
        parts += [text(ROLE, role_px, "#2563eb", "font-weight:bold;padding-top:2px;"),
                  text(LOC, loc_px, "#64748b", "padding:1px 0 8px;")]
    else:
        parts += [text(ROLE, role_px, "#2563eb", f"font-weight:bold;padding:{role_pad};")]
    parts.append(badges(badge_px, badge_gap))
    return "".join(parts)


def horiz(left, right, h, gap=20):
    bar = f'<img src="icons/bar-v.png" width="3" height="{h}" alt="" style="display:block;border:0;">'
    right_col = (f'<table {T}><tr><td width="3" style="width:3px;font-size:0;line-height:0;vertical-align:middle;">{bar}</td>'
                 f'<td style="padding:2px 0 2px {gap}px;vertical-align:middle;">{right}</td></tr></table>')
    return (block(left, style=f"padding:2px {gap}px 10px 0;text-align:center;vertical-align:middle;", )
            .replace('<td style="padding', '<td align="center" style="padding', 1)
            + block(right_col, style="padding-bottom:4px;"))


# A — clásica
A = sig("sig-a", f'''<table {T} width="100%">
<tr><td align="center" style="{F}font-size:28px;line-height:34px;font-weight:bold;color:#0f172a;">{NAME_L}</td></tr>
<tr><td align="center">{text(TITLE, 14, "#64748b", "padding-top:6px;")}</td></tr>
<tr><td align="center">{text(ROLE, 15, "#475569", "padding-top:4px;")}</td></tr>
<tr><td style="padding:14px 0;font-size:0;line-height:0;">{bar_h(3)}</td></tr>
<tr><td>{block(rows([crow([PIN], "blue"), crow([WA], "blue"), crow([MAIL], "blue")]), width="280")}{block(rows([crow([LI], "blue"), crow([GH], "blue")]))}</td></tr>
<tr><td style="padding-top:12px;"><table {T} width="100%"><tr><td style="border-top:1px solid #e5e7eb;padding-top:12px;" align="center">{badges()}</td></tr></table></td></tr>
</table>''')

# B — horizontal con barra
B = sig("sig-b", horiz(left_block(22, 12, 13, 12, 26, 8),
                       rows([crow([WA]), crow([MAIL]), crow([LI]), crow([GH])]), 117, gap=22))

# C — oscura
Y = dict(variant="yellow", color="#cbd5e1")
C = sig("sig-c", f'''<table {T} width="100%" bgcolor="#0f172a" style="background-color:#0f172a;">
<tr><td style="font-size:0;line-height:0;">{bar_h(4)}</td></tr>
<tr><td style="padding:20px 26px 22px;">
{block(text(NAME_S, 24, "#ffffff", "font-weight:bold;") + text(TITLE, 12, "#94a3b8", "padding-top:2px;") + text(ROLE, 13, "#93c5fd", "padding-top:2px;"), style="padding:0 16px 10px 0;")}
{block(badges(26, 8, "right"), align="right", style="padding-bottom:10px;")}
<table {T} width="100%"><tr><td style="padding-top:4px;">
{block(rows([crow([WA], **Y), crow([MAIL], **Y), crow([PIN], **Y)]), width="254")}{block(rows([crow([LI], **Y), crow([GH], **Y)]))}
</td></tr></table>
</td></tr></table>''', line=False)

# D — compacta
dots = ' <span style="color:#93c5fd;font-weight:bold;">·</span> '
stack_txt = dots.join(nb(s) for s in ["Python", "Odoo", "Django", "PostgreSQL", "Linux", "AI Automation"])
socials = (f'<table {T}><tr><td style="padding-right:10px;"><a href="{LI[0]}">{img("linkedin-dark", 17, "LinkedIn")}</a></td>'
           f'<td><a href="{GH[0]}">{img("github-dark", 17, "GitHub")}</a></td></tr></table>')
D = sig("sig-d", f'''<table {T} width="100%"><tr>
<td style="border-left:4px solid #2563eb;padding:12px 0 12px 18px;">
<table {T} width="100%"><tr><td>
{block(NAME_S, style=F + "font-size:17px;line-height:22px;font-weight:bold;color:#0f172a;padding-right:10px;")}
{block(TITLE, style=F + "font-size:13px;line-height:22px;color:#64748b;padding-right:16px;")}
{block(LOC, align="right", style=F + "font-size:12px;line-height:22px;color:#94a3b8;")}
</td></tr><tr><td style="padding-top:4px;">
{block(rows([crow([WA], "blue", 14, 13, gap=8, pad=2)]), style="padding-right:16px;")}
{block(rows([crow([MAIL], "blue", 14, 13, gap=8, pad=2)]), style="padding-right:16px;")}
{block(socials, align="right", style="padding-top:2px;")}
</td></tr><tr><td align="center" style="padding-top:8px;{F}font-size:12px;line-height:18px;color:#64748b;">{stack_txt}</td></tr>
</table></td></tr></table>''')

# E — horizontal compacta
SMALL = dict(px=14, size=13, gap=8, pad=3)
E = sig("sig-e", horiz(left_block(18, 12, 12, 11, 20, 5),
                       rows([crow([WA], **SMALL), crow([MAIL], **SMALL), crow([LI, GH], **SMALL)]), 102, gap=16))

# F — ubicación a la derecha
F_ = sig("sig-f", horiz(left_block(18, 12, 12, 11, 20, 5, loc=False, role_pad="2px 0 7px"),
                        rows([crow([WA, PIN], **SMALL), crow([MAIL], **SMALL), crow([LI, GH], **SMALL)]), 86, gap=16))

# G — F con letra de B
G = sig("sig-g", horiz(left_block(22, 13, 13, 12, 26, 8, loc=False),
                       rows([crow([WA, PIN]), crow([MAIL]), crow([LI, GH])]), 104, gap=20))

OPTIONS = [("A — Clásica", A, "sig-a"), ("B — Horizontal con barra", B, "sig-b"), ("C — Oscura", C, "sig-c"),
           ("D — Compacta", D, "sig-d"), ("E — Horizontal compacta", E, "sig-e"),
           ("F — Horizontal compacta, ubicación a la derecha", F_, "sig-f"), ("G — Como F, con letra de B", G, "sig-g")]

cards = "\n".join(f'''<section>
  <div class="head"><h2>{t}</h2><button class="copy" data-target="{sid}">Copiar firma</button></div>
  <div class="card">{html}</div>
</section>''' for t, html, sid in OPTIONS)

OUT.write_text(f'''<!doctype html>
<html lang="es">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Firmas de correo</title>
<style>
  body{{margin:0;padding:32px 16px;background:#e5e7eb;font-family:Arial,Helvetica,sans-serif;color:#1f2937}}
  main{{max-width:640px;margin:0 auto}}
  section{{margin-bottom:28px}}
  .head{{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px}}
  h2{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#6b7280;margin:0}}
  .card{{background:#fff;border-radius:10px;padding:8px 20px 20px;overflow-x:auto}}
  .copy{{font:600 13px Arial,sans-serif;color:#fff;background:#2563eb;border:0;border-radius:6px;padding:7px 12px;cursor:pointer;white-space:nowrap}}
  .copy:hover{{background:#1d4ed8}}
  .copy.ok{{background:#16a34a}}
  .note{{font-size:13px;color:#475569;line-height:1.5;margin:0 0 24px}}
</style>
<main>
<p class="note">Pulsa <b>Copiar firma</b> y pega (Ctrl+V) en Gmail → Configuración → Firma, o en Outlook → Firmas.</p>
{cards}
</main>
<script>
const BASE = 'https://eduardomoarc.github.io/mail-card/icons/';
document.querySelectorAll('button.copy').forEach(btn => btn.addEventListener('click', async () => {{
  const sig = document.getElementById(btn.dataset.target).cloneNode(true);
  sig.removeAttribute('id');
  // icons must be absolute URLs so Gmail/Outlook can load them
  sig.querySelectorAll('img').forEach(i => i.src = BASE + i.getAttribute('src').split('/').pop());
  const html = sig.outerHTML;
  try {{
    await navigator.clipboard.write([new ClipboardItem({{
      'text/html': new Blob([html], {{type: 'text/html'}}),
      'text/plain': new Blob([sig.textContent.replace(/\\s+/g, ' ').trim()], {{type: 'text/plain'}})
    }})]);
  }} catch (e) {{
    // fallback: select a rendered copy and use execCommand
    const box = document.createElement('div');
    box.style.cssText = 'position:fixed;left:-10000px;top:0';
    box.innerHTML = html;
    document.body.appendChild(box);
    const r = document.createRange(); r.selectNodeContents(box);
    const s = getSelection(); s.removeAllRanges(); s.addRange(r);
    document.execCommand('copy'); s.removeAllRanges(); box.remove();
  }}
  btn.textContent = '¡Copiada!'; btn.classList.add('ok');
  setTimeout(() => {{ btn.textContent = 'Copiar firma'; btn.classList.remove('ok'); }}, 1500);
}}));
</script>
</html>
''')
print("ok", len(OUT.read_text()))
