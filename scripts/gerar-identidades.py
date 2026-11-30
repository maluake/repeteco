#!/usr/bin/env python3
"""
REPETECO — gera logos e banners ILUSTRATIVOS para os brechós que estavam sem
foto de capa e/ou logo, e a carga supabase/carga/8_identidades_brechos.sql.

Os desenhos são tipográficos, criados para o Repeteco: NÃO são as marcas
oficiais das lojas (o texto alternativo de cada SVG diz isso). A carga só
preenche o que está vazio — se o brechó (ou o dono) já tiver enviado capa ou
logo, nada é sobrescrito.

Uso: python3 scripts/gerar-identidades.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGOS = ROOT / "assets" / "img" / "brechos"
CAPAS = LOGOS / "capas"
SQL = ROOT / "supabase" / "carga" / "8_identidades_brechos.sql"

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Arial Black', 'Helvetica Neue', Arial, sans-serif"

# Paletas (fundo, fundo escuro, destaque, texto, detalhe) a partir das cores da marca.
PAL = {
    "ameixa": ("#340C3D", "#1f0725", "#E8D44D", "#FFFFDF", "#A0CAC6"),
    "teal": ("#1f5f5b", "#123c3a", "#E8D44D", "#FFFFDF", "#F2A97F"),
    "terracota": ("#9a4a2e", "#6b301c", "#FFE8B0", "#FFFFDF", "#E8D44D"),
    "oliva": ("#4f5a2a", "#323a18", "#F2C14E", "#FFFFDF", "#D9E3B0"),
    "marinho": ("#22335c", "#141f3a", "#F28C8C", "#FFFFDF", "#A0CAC6"),
    "vinho": ("#6d1f33", "#46121f", "#F7C6A3", "#FFFFDF", "#E8D44D"),
    "mostarda": ("#b8862b", "#7d5a17", "#340C3D", "#FFFFDF", "#FFF1C2"),
    "grafite": ("#2b2b2e", "#161618", "#E8D44D", "#FFFFDF", "#F28C8C"),
    "rosa": ("#b5506d", "#7e3049", "#FFFFDF", "#FFFFDF", "#FFD3A8"),
}

# slug, nome, linha 1 do logo, linha 2 do logo, paleta, estilo (serif/sans), motivo do banner
B = [
    ("brecho-chique", "Brechó Chique", "Chique", "BRECHÓ", "vinho", "serif", "losangos"),
    ("brecho-radiola", "Brechó Radiola", "Radiola", "BRECHÓ", "mostarda", "serif", "disco"),
    ("brecho-varal-do-beco", "Brechó Varal do Beco", "Varal", "DO BECO", "teal", "serif", "varal"),
    ("brecho-volta-ao-mundo", "Brechó Volta ao Mundo", "Volta", "AO MUNDO", "marinho", "serif", "meridianos"),
    ("capricho-a-toa", "Capricho à Toa", "Capricho", "À TOA", "rosa", "serif", "bolinhas"),
    ("dig-for-fashion-augusta", "Dig For Fashion - Augusta", "DIG", "FOR FASHION", "grafite", "sans", "listras"),
    ("dig-for-fashion-tatuape", "Dig For Fashion - Tatuapé", "DIG", "FOR FASHION", "oliva", "sans", "listras"),
    ("frou-frou-vintage", "Frou Frou Vintage", "Frou Frou", "VINTAGE", "rosa", "serif", "babados"),
    ("fundinho-brecho", "Fundinho Brechó", "Fundinho", "BRECHÓ", "terracota", "serif", "cabides"),
    ("gato-bravo", "Gato Bravo", "GATO", "BRAVO", "terracota", "sans", "xadrez"),
    ("gato-preto-brecho", "Gato Preto Brechó", "Gato Preto", "BRECHÓ", "grafite", "serif", "bolinhas"),
    ("i-need-brecho", "I Need Brechó", "I NEED", "BRECHÓ", "ameixa", "sans", "losangos"),
    ("memorial-da-moda", "Memorial da Moda", "Memorial", "DA MODA", "ameixa", "serif", "cabides"),
    ("minha-avo-tinha", "Minha Avó Tinha", "Minha Avó", "TINHA", "teal", "serif", "babados"),
    ("peca-rara-brecho-vila-madalena", "Peça Rara Brechó - Vila Madalena", "Peça Rara", "BRECHÓ", "marinho", "serif", "xadrez"),
    ("spazio-vintage-brecho", "Spazio Vintage Brechó", "Spazio", "VINTAGE", "oliva", "serif", "meridianos"),
    ("vo-judith-brecho-vintage", "Vó Judith Brechó Vintage", "Vó Judith", "VINTAGE", "vinho", "serif", "cabides"),
]

W, H = 2100, 700  # mesma proporção de .shop-cover (21:7)


def fit(texto, largura, base, fator):
    """Tamanho de fonte que cabe na largura (estimativa por caractere)."""
    return min(base, int(largura / (max(len(texto), 1) * fator)))


def logo(nome, l1, l2, pal, estilo):
    bg, escuro, dest, txt, det = PAL[pal]
    fam = SERIF if estilo == "serif" else SANS
    f1 = fit(l1, 270, 92 if estilo == "serif" else 84, 0.52 if estilo == "serif" else 0.72)
    f2 = fit(l2, 250, 28, 0.9)
    ital = ' font-style="italic"' if estilo == "serif" else ' font-weight="900"'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-label="{escape(nome)} — identidade ilustrativa (não é o logo oficial)">
  <!-- Identidade ILUSTRATIVA criada para o Repeteco; não é o logo oficial da loja. Gerado por scripts/gerar-identidades.py -->
  <rect width="400" height="400" rx="200" fill="{bg}"/>
  <circle cx="200" cy="200" r="172" fill="none" stroke="{dest}" stroke-width="4"/>
  <circle cx="200" cy="200" r="160" fill="none" stroke="{det}" stroke-width="1.5" stroke-dasharray="4 7"/>
  <text x="200" y="{208 if f1 > 60 else 204}" text-anchor="middle" font-family="{fam}" font-size="{f1}"{ital} fill="{txt}">{escape(l1)}</text>
  <path d="M150 232 H250" stroke="{dest}" stroke-width="3"/>
  <text x="200" y="272" text-anchor="middle" font-family="{fam}" font-size="{f2}" letter-spacing="{10 if len(l2) < 9 else 6}" fill="{dest}">{escape(l2)}</text>
</svg>
"""


def motivo(tipo, cor, cor2):
    """Padrão decorativo que cobre o banner inteiro (desenhado em baixa opacidade)."""
    p = []
    if tipo == "listras":
        for x in range(-700, W + 700, 70):
            p.append(f'<path d="M{x} 0 L{x + 700} {H}" stroke="{cor}" stroke-width="22"/>')
    elif tipo == "bolinhas":
        for i, y in enumerate(range(35, H + 70, 70)):
            for x in range(35 + (35 if i % 2 else 0), W + 70, 70):
                p.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{cor}"/>')
    elif tipo == "losangos":
        for i, y in enumerate(range(0, H + 120, 60)):
            for x in range(60 if i % 2 else 0, W + 120, 120):
                p.append(f'<path d="M{x} {y - 30} L{x + 30} {y} L{x} {y + 30} L{x - 30} {y} Z" fill="none" stroke="{cor}" stroke-width="3"/>')
    elif tipo == "xadrez":
        for x in range(0, W, 90):
            p.append(f'<rect x="{x}" y="0" width="45" height="{H}" fill="{cor}"/>')
        for y in range(0, H, 90):
            p.append(f'<rect x="0" y="{y}" width="{W}" height="45" fill="{cor2}"/>')
    elif tipo == "disco":
        for cx in (260, 1840):
            for r in range(40, 520, 26):
                p.append(f'<circle cx="{cx}" cy="350" r="{r}" fill="none" stroke="{cor}" stroke-width="5"/>')
    elif tipo == "meridianos":
        for cx in (300, 1800):
            for rx in range(30, 330, 60):
                p.append(f'<ellipse cx="{cx}" cy="350" rx="{rx}" ry="300" fill="none" stroke="{cor}" stroke-width="4"/>')
            for y in range(110, 620, 80):
                p.append(f'<path d="M{cx - 300} {y} H{cx + 300}" stroke="{cor}" stroke-width="3"/>')
            p.append(f'<circle cx="{cx}" cy="350" r="300" fill="none" stroke="{cor}" stroke-width="6"/>')
    elif tipo == "babados":
        for y in range(40, H + 60, 60):
            d = f"M0 {y}" + "".join(f" q 30 -34 60 0" for _ in range(0, W + 60, 60))
            p.append(f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="4"/>')
    elif tipo in ("cabides", "varal"):
        linhas = (120,) if tipo == "varal" else (110, 420)
        for y0 in linhas:
            p.append(f'<path d="M0 {y0} Q{W / 2} {y0 + 50} {W} {y0}" fill="none" stroke="{cor}" stroke-width="5"/>')
            for x in range(90, W, 180):
                yy = y0 + 50 * (1 - ((x - W / 2) / (W / 2)) ** 2)
                if tipo == "cabides":
                    p.append(f'<path d="M{x} {yy} q0 -18 14 -18 q14 0 14 14 q0 10 -14 18 L{x - 70} {yy + 70} H{x + 98} L{x + 14} {yy + 14}" fill="none" stroke="{cor}" stroke-width="5" stroke-linejoin="round"/>')
                else:
                    alt = 150 + (x // 180 % 3) * 40
                    p.append(f'<path d="M{x - 50} {yy} h100 l20 {alt} h-140 Z" fill="{cor}"/>')
                    p.append(f'<path d="M{x - 10} {yy - 14} v28 M{x + 10} {yy - 14} v28" stroke="{cor2}" stroke-width="6"/>')
    return "\n    ".join(p)


def capa(nome, l1, l2, pal, estilo, tipo):
    bg, escuro, dest, txt, det = PAL[pal]
    fam = SERIF if estilo == "serif" else SANS
    f1 = fit(l1, 1100, 190 if estilo == "serif" else 170, 0.5 if estilo == "serif" else 0.74)
    ital = ' font-style="italic"' if estilo == "serif" else ' font-weight="900"'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{escape(nome)} — capa ilustrativa">
  <!-- Capa ILUSTRATIVA criada para o Repeteco (não é foto da loja). Gerado por scripts/gerar-identidades.py -->
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{bg}"/>
      <stop offset="1" stop-color="{escuro}"/>
    </linearGradient>
    <radialGradient id="v" cx=".5" cy=".5" r=".6">
      <stop offset=".35" stop-color="{escuro}" stop-opacity=".9"/>
      <stop offset="1" stop-color="{escuro}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  <g opacity=".18">
    {motivo(tipo, det, dest)}
  </g>
  <ellipse cx="{W / 2}" cy="{H / 2}" rx="800" ry="330" fill="url(#v)"/>
  <text x="{W / 2}" y="{H / 2 + f1 * 0.25}" text-anchor="middle" font-family="{fam}" font-size="{f1}"{ital} fill="{txt}">{escape(l1)}</text>
  <path d="M{W / 2 - 120} {H / 2 + f1 * 0.25 + 50} H{W / 2 + 120}" stroke="{dest}" stroke-width="5"/>
  <text x="{W / 2}" y="{H / 2 + f1 * 0.25 + 118}" text-anchor="middle" font-family="{fam}" font-size="48" letter-spacing="18" fill="{dest}">{escape(l2)}</text>
</svg>
"""


def q(v):
    return "'" + v.replace("'", "''") + "'"


def main():
    CAPAS.mkdir(parents=True, exist_ok=True)
    slugs = [b[0] for b in B]
    assert len(set(slugs)) == len(slugs)
    for slug, nome, l1, l2, pal, est, tipo in B:
        (LOGOS / f"{slug}.svg").write_text(logo(nome, l1, l2, pal, est), encoding="utf-8")
        (CAPAS / f"{slug}.svg").write_text(capa(nome, l1, l2, pal, est, tipo), encoding="utf-8")

    L = [
        "-- ============================================================",
        "-- REPETECO — carga 8: logo e capa ilustrativos para brechós sem imagem",
        "-- Gerado por scripts/gerar-identidades.py (não edite à mão).",
        "-- Só preenche o que está VAZIO: capa ou logo já enviados (pelo dono ou",
        "-- pela administração) nunca são substituídos. Pode ser repetido.",
        "-- Os desenhos (assets/img/brechos/ e assets/img/brechos/capas/) são",
        "-- ilustrativos, criados para o Repeteco — não são as marcas oficiais.",
        "-- ============================================================",
        "",
        "begin;",
        "",
        "update public.brechos b",
        "   set logo_url  = coalesce(nullif(btrim(b.logo_url), ''), v.logo),",
        "       foto_capa = coalesce(nullif(btrim(b.foto_capa), ''), v.capa)",
        "  from (values",
    ]
    rows = [f"    ({q(s)}, {q(f'/assets/img/brechos/{s}.svg')}, {q(f'/assets/img/brechos/capas/{s}.svg')})" for s in slugs]
    L.append(",\n".join(rows))
    L += [
        "  ) as v(slug, logo, capa)",
        " where b.slug = v.slug",
        "   and (nullif(btrim(b.logo_url), '') is null or nullif(btrim(b.foto_capa), '') is null);",
        "",
        "commit;",
        "",
    ]
    SQL.write_text("\n".join(L), encoding="utf-8")
    print(f"{len(B)} logos e capas gerados; SQL em {SQL.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
