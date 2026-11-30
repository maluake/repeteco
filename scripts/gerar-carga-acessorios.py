#!/usr/bin/env python3
"""
REPETECO — gera supabase/carga/9_capas_e_acessorios.sql e 10_remover_acessorios.sql

1. Troca os banners ILUSTRATIVOS em SVG (carga 8) por FOTOS do Unsplash de
   brechó, arara e gente estilosa. Só troca onde a capa ainda é o SVG da
   carga 8 — capa enviada pelo dono ou pela administração não é tocada.
   Os logos continuam os mesmos.
2. Cria 2 brechós FICTÍCIOS de demonstração (origem 'demonstracao'):
   - Penduricalho: óculos, brincos, bijuterias e lenço (42 peças)
   - Clique Antigo: câmeras e lente (11 peças)

Fotos: Unsplash (licença Unsplash, uso livre), conferidas uma a uma. Os ids
vêm de scripts/dados/unsplash-capas.txt e unsplash-acessorios.txt pela
REFERÊNCIA conferida visualmente (ex.: "C054"), não por id digitado à mão.

Uso: python3 scripts/gerar-carga-acessorios.py
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DADOS = ROOT / "scripts" / "dados"
MARCA = "Peça de demonstração — foto ilustrativa (Unsplash)."


def ler(nome):
    return dict(l.split() for l in (DADOS / nome).read_text().splitlines() if l.strip())


CAPA = ler("unsplash-capas.txt")
FOTO = ler("unsplash-acessorios.txt")


def url(pid, w):
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=80"


# brechó (slug) -> foto da capa
CAPAS = {
    "brecho-chique": "C091", "brecho-radiola": "L055", "brecho-varal-do-beco": "L009",
    "brecho-volta-ao-mundo": "L037", "capricho-a-toa": "L001", "dig-for-fashion-augusta": "C031",
    "dig-for-fashion-tatuape": "C037", "frou-frou-vintage": "C043", "fundinho-brecho": "C059",
    "gato-bravo": "L061", "gato-preto-brecho": "L032", "i-need-brecho": "C001",
    "memorial-da-moda": "L030", "minha-avo-tinha": "L056", "peca-rara-brecho-vila-madalena": "L102",
    "spazio-vintage-brecho": "D004", "vo-judith-brecho-vintage": "L014",
}

SEMANA = lambda abre, fecha, sab=None: [None] + [{"abre": abre, "fecha": fecha}] * 5 + [sab or {"abre": abre, "fecha": fecha}]

BRECHOS = [
    dict(slug="penduricalho", nome="Penduricalho", bairro="Perdizes", lat=-23.5367, lng=-46.6776,
         endereco="Região da Rua Cardoso de Almeida (endereço de demonstração)",
         categorias=["brechó", "acessórios", "bijuterias"], capa="C007",
         logo=("Penduricalho", "ACESSÓRIOS", "terracota", "serif"),
         horarios=SEMANA("10:00", "19:00", {"abre": "10:00", "fecha": "15:00"}),
         descricao=("Brechó de acessórios em Perdizes: óculos de sol de todas as décadas, brincos, colares, "
                    "anéis, pulseiras e lenços, quase tudo abaixo de R$ 100. O detalhe que fecha o look. "
                    "Perfil de demonstração do Repeteco.")),
    dict(slug="clique-antigo", nome="Clique Antigo", bairro="República", lat=-23.5440, lng=-46.6375,
         endereco="Região da Rua Conselheiro Crispiniano (endereço de demonstração)",
         categorias=["brechó", "câmeras", "colecionáveis"], capa="C038",
         logo=("Clique", "ANTIGO", "grafite", "serif"),
         horarios=SEMANA("09:00", "18:00", {"abre": "09:00", "fecha": "13:00"}),
         descricao=("Câmeras usadas e revisadas no centro: analógicas de filme, instantâneas, compactas e "
                    "digitais, além de lentes. Testamos tudo antes de pôr na vitrine. "
                    "Perfil de demonstração do Repeteco.")),
]

# (foto, brechó, título, tipo, tamanho, preço, preço original, condição, estilo, gênero, descrição)
P = [
    # ------------------------------------------------ Penduricalho: óculos
    ("C054", "penduricalho", "Óculos de sol quadrado preto", "oculos", "Único", 89, 120, "otimo", "vintage", "unissex",
     "Armação de acetato preto, lentes escuras e hastes firmes. O quadrado clássico que vai com tudo."),
    ("C064", "penduricalho", "Óculos de sol clubmaster degradê", "oculos", "Único", 79, None, "otimo", "vintage", "unissex",
     "Armação clubmaster preta com aro inferior de metal e lente degradê cinza."),
    ("C056", "penduricalho", "Armação clubmaster tartaruga", "oculos", "Único", 69, None, "bom", "vintage", "unissex",
     "Armação de grau estilo clubmaster, acetato tartaruga e metal dourado. Lentes de demonstração, troque pelas suas."),
    ("C068", "penduricalho", "Armação clubmaster preta", "oculos", "Único", 59, None, "bom", "vintage", "unissex",
     "Armação de grau preta com aro de metal embaixo. Leve marca de uso nas hastes."),
    ("C094", "penduricalho", "Armação redonda de metal prata", "oculos", "Único", 55, None, "otimo", "anos-90", "unissex",
     "Armação fininha de metal prateado, aro redondo grande. Fica ótima com camisa larga."),
    ("C018", "penduricalho", "Óculos de sol gatinho nude", "oculos", "Único", 75, None, "otimo", "y2k", "feminino",
     "Armação gatinho em tom nude com lentes marrons degradê. Delicado e muito anos 2000."),
    ("C020", "penduricalho", "Óculos de sol redondo rosé", "oculos", "Único", 49, None, "bom", "y2k", "feminino",
     "Armação translúcida rosé com lentes claras. Vem com estojo amarelo."),
    ("C058", "penduricalho", "Óculos de sol transparente lente âmbar", "oculos", "Único", 65, None, "otimo", "anos-70", "unissex",
     "Armação de acetato cristal e lente âmbar espelhada. Cara de verão setentinha."),
    ("C051", "penduricalho", "Óculos de sol retangular lente roxa", "oculos", "Único", 45, None, "bom", "y2k", "unissex",
     "Armação preta retangular com lente roxa degradê. Puro Y2K."),
    ("C006", "penduricalho", "Óculos de sol arredondado preto", "oculos", "Único", 49, None, "bom", "vintage", "unissex",
     "Armação preta arredondada com lentes escuras. Básico para levar na bolsa."),
    ("C004", "penduricalho", "Óculos de sol redondo lente espelhada", "oculos", "Único", 55, None, "bom", "anos-70", "feminino",
     "Armação redonda grande com lente espelhada prata. Fotografado no corpo para dar ideia do tamanho."),
    ("L075", "penduricalho", "Óculos de sol clubmaster verde-garrafa", "oculos", "Único", 69, None, "otimo", "vintage", "unissex",
     "Clubmaster com lente verde escura. Combina com camisa branca e saia de botões."),
    ("L072", "penduricalho", "Óculos de sol de armação fina", "oculos", "Único", 39, None, "bom", "anos-90", "feminino",
     "Armação fininha preta com lentes pequenas, bem anos 90."),
    ("L005", "penduricalho", "Óculos de sol redondo de metal", "oculos", "Único", 59, None, "otimo", "anos-70", "masculino",
     "Aro redondo de metal dourado e lente escura. Fica ótimo com jaqueta de couro."),
    # ------------------------------------------------ Penduricalho: brincos
    ("C036", "penduricalho", "Brinco longo de strass com pedra azul", "bijuteria", "Único", 45, None, "otimo", "vintage", "feminino",
     "Par de brincos longos com strass e pedra azul em gota. Para festa."),
    ("C107", "penduricalho", "Brinco gota rosé com strass", "bijuteria", "Único", 35, None, "otimo", "vintage", "feminino",
     "Par de brincos pendentes com pedra rosé em gota e contorno de strass."),
    ("C108", "penduricalho", "Brinco coração de cristal azul", "bijuteria", "Único", 25, None, "nova", "y2k", "feminino",
     "Par de brincos de gancho dourado com coração de cristal azul. Sem uso."),
    ("C096", "penduricalho", "Argola dourada torcida", "bijuteria", "Único", 29, None, "otimo", "anos-90", "feminino",
     "Par de argolas médias douradas com textura de corrente torcida."),
    ("D015", "penduricalho", "Argola pequena prateada", "bijuteria", "Único", 19, None, "bom", "casual", "feminino",
     "Par de argolinhas prateadas para o dia a dia."),
    ("L064", "penduricalho", "Brinco longo dourado franjado", "bijuteria", "Único", 39, None, "otimo", "vintage", "feminino",
     "Par de brincos longos dourados com pingentes em cascata. Fotografado no corpo."),
    ("C074", "penduricalho", "Conjunto colar e brincos dourados", "bijuteria", "Único", 89, 130, "otimo", "vintage", "feminino",
     "Gargantilha dourada trabalhada com pedras vinho e o par de brincos combinando."),
    # ------------------------------------------------ Penduricalho: lenço
    ("C085", "penduricalho", "Lenço listrado com franja", "acessorio", "Único", 29, None, "bom", "vintage", "unissex",
     "Lenço de tecido leve listrado em vinho, cinza e azul, com franjas. Vira bandana, faixa de cabelo ou cachecol."),
    # ------------------------------------------------ Penduricalho: bijuterias
    ("C025", "penduricalho", "Colar de pérolas com estojo", "bijuteria", "Único", 79, None, "otimo", "vintage", "feminino",
     "Colar de pérolas de fio único com fecho de strass. Vem no estojo vermelho."),
    ("C088", "penduricalho", "Colar fino com pérola", "bijuteria", "Único", 35, None, "otimo", "minimalista", "feminino",
     "Corrente dourada fininha com uma pérola pendente."),
    ("C066", "penduricalho", "Colar coração de strass", "bijuteria", "Único", 39, None, "otimo", "y2k", "feminino",
     "Corrente prateada com pingente de coração vazado cravejado."),
    ("C100", "penduricalho", "Colar com pingente dourado", "bijuteria", "Único", 29, None, "bom", "minimalista", "feminino",
     "Corrente dourada fina com pingente pequeno. Fotografado no corpo."),
    ("C110", "penduricalho", "Colar de elos grossos dourado", "bijuteria", "Único", 49, None, "otimo", "anos-90", "feminino",
     "Corrente de elos grossos dourada, fecho firme. Vai bem com camiseta preta."),
    ("C111", "penduricalho", "Mix de colares com medalha", "bijuteria", "Único", 55, None, "otimo", "boho", "feminino",
     "Três correntes douradas de tamanhos diferentes, uma com medalha redonda."),
    ("D034", "penduricalho", "Choker de malha dourada", "bijuteria", "Único", 39, None, "otimo", "anos-90", "feminino",
     "Gargantilha lisa de malha dourada achatada, bem anos 90."),
    ("C055", "penduricalho", "Pulseira de strass", "bijuteria", "Único", 45, None, "otimo", "vintage", "feminino",
     "Pulseira prateada de elos ovais cravejados de strass. Brilha muito à noite."),
    ("C089", "penduricalho", "Pulseira rosé com zircônias", "bijuteria", "Único", 39, None, "nova", "vintage", "feminino",
     "Pulseira rígida em tom rosé com zircônias em trama de laços. Sem uso."),
    ("C069", "penduricalho", "Pulseira fina dourada", "bijuteria", "Único", 19, None, "bom", "minimalista", "feminino",
     "Pulseira de corrente fininha dourada com fecho de mosquetão."),
    ("C077", "penduricalho", "Pulseira de elos grossos dourada", "bijuteria", "Único", 35, None, "otimo", "anos-80", "feminino",
     "Pulseira de corrente grossa dourada. Pesadinha e muito anos 80."),
    ("D005", "penduricalho", "Kit braceletes dourados", "bijuteria", "Único", 45, None, "bom", "boho", "feminino",
     "Conjunto de braceletes finos dourados e um bracelete largo vazado. Fotografado no corpo."),
    ("D024", "penduricalho", "Lote de pulseiras e colares dourados", "bijuteria", "Único", 59, None, "bom", "vintage", "feminino",
     "Várias pulseirinhas torcidas e duas correntes douradas, vendidas juntas."),
    ("D021", "penduricalho", "Lote de bijuterias variadas", "bijuteria", "Único", 79, None, "marcas", "vintage", "feminino",
     "Mistura de argolas, correntes, pingentes e broches dourados e prateados. Para garimpar em casa."),
    ("C079", "penduricalho", "Anel solitário com halo", "bijuteria", "Único", 39, None, "otimo", "vintage", "feminino",
     "Anel prateado com pedra central clara, halo rosé e aro cravejado."),
    ("C083", "penduricalho", "Trio de anéis com pedras", "bijuteria", "Único", 49, None, "otimo", "boho", "feminino",
     "Três anéis dourados: um com pedra verde-água, um com pedra laranja e um liso. Vendidos juntos."),
    ("C109", "penduricalho", "Trio de anéis delicados dourados", "bijuteria", "Único", 39, None, "nova", "minimalista", "feminino",
     "Três aneizinhos dourados com detalhes cravejados, na caixinha. Sem uso."),
    ("D008", "penduricalho", "Anel prateado cruzado", "bijuteria", "Único", 29, None, "otimo", "y2k", "feminino",
     "Anel prateado de aro duplo cruzado, um deles cravejado."),
    ("D017", "penduricalho", "Anel flor de pedras", "bijuteria", "Único", 55, None, "otimo", "vintage", "feminino",
     "Anel grande em forma de flor com pedras roxas e amarelas e contorno de strass."),
    ("D019", "penduricalho", "Anel com pedra rosa", "bijuteria", "Único", 45, None, "otimo", "vintage", "feminino",
     "Anel rosé com pedra retangular rosa cercada de strass."),
    # ------------------------------------------------ Clique Antigo: câmeras
    ("C012", "clique-antigo", "Câmera analógica Canon AE-1", "eletronico", None, 890, 1100, "bom", "anos-70", "unissex",
     "Câmera de filme 35 mm Canon AE-1 com lente 50 mm. Corpo prata e preto, fotômetro funcionando."),
    ("C003", "clique-antigo", "Câmera compacta Konica a filme", "eletronico", None, 420, None, "bom", "anos-70", "unissex",
     "Compacta 35 mm Konica de telêmetro, lente fixa. Marcas de uso no corpo, mecânica revisada."),
    ("C013", "clique-antigo", "Câmera bi-objetiva de médio formato", "eletronico", None, 1200, None, "bom", "vintage", "unissex",
     "Câmera TLR de médio formato (filme 120), com visor de cima. Peça de colecionador, funcionando."),
    ("C082", "clique-antigo", "Câmera analógica Fujica", "eletronico", None, 520, None, "bom", "anos-70", "unissex",
     "Câmera de filme 35 mm Fujica com lente e alça. Corpo com marcas de uso."),
    ("C034", "clique-antigo", "Câmera instantânea Polaroid OneStep", "eletronico", None, 450, 600, "otimo", "anos-80", "unissex",
     "Polaroid OneStep branca com faixa colorida, usa filme instantâneo. Testada."),
    ("C021", "clique-antigo", "Câmera compacta digital retrô prata", "eletronico", None, 2900, None, "otimo", "vintage", "unissex",
     "Digital de lente fixa com visual de telêmetro clássico, corpo prata. Acompanha alça."),
    ("C002", "clique-antigo", "Câmera mirrorless Fujifilm com lente", "eletronico", None, 2400, None, "otimo", "casual", "unissex",
     "Mirrorless Fujifilm de corpo preto com lente zoom. Pouco uso."),
    ("C014", "clique-antigo", "Câmera DSLR Canon full frame", "eletronico", None, 3200, None, "bom", "casual", "unissex",
     "DSLR Canon profissional com lente. Contagem de cliques informada na loja."),
    ("C016", "clique-antigo", "Câmera DSLR Canon de entrada", "eletronico", None, 1300, None, "bom", "casual", "unissex",
     "DSLR Canon compacta com lente do kit. Boa para quem está começando."),
    ("C052", "clique-antigo", "Câmera DSLR Nikon com lente 50 mm", "eletronico", None, 2800, None, "bom", "casual", "unissex",
     "DSLR Nikon de corpo preto com lente fixa 50 mm. Marcas leves de uso."),
    ("C095", "clique-antigo", "Lente grande-angular com para-sol", "eletronico", None, 1500, None, "otimo", "casual", "unissex",
     "Lente zoom grande-angular com para-sol pétala. Vidros sem fungo nem riscos."),
]


def q(v):
    if v is None:
        return "null"
    return "'" + str(v).replace("'", "''") + "'"


def main():
    # logos dos brechós novos, no mesmo desenho dos da carga 8
    spec = importlib.util.spec_from_file_location("ident", ROOT / "scripts" / "gerar-identidades.py")
    ident = importlib.util.module_from_spec(spec); spec.loader.exec_module(ident)
    for b in BRECHOS:
        l1, l2, pal, est = b["logo"]
        b["logo_url"] = f"/assets/img/brechos/{b['slug']}.svg"
        (ident.LOGOS / f"{b['slug']}.svg").write_text(ident.logo(b["nome"], l1, l2, pal, est), encoding="utf-8")

    refs = [p[0] for p in P]
    assert len(set(refs)) == len(refs), "foto repetida"
    pids = [FOTO[r] for r in refs] + [CAPA[r] for r in CAPAS.values()] + [CAPA[b["capa"]] for b in BRECHOS]
    assert len(set(pids)) == len(pids), "mesma foto usada duas vezes"
    usadas = set()
    for f in ("4_catalogo_brechos_y2k.sql", "6_brechos_demo_garimpo.sql"):
        usadas |= set(__import__("re").findall(r"photo-[0-9]+-[0-9a-f]+", (ROOT / "supabase" / "carga" / f).read_text()))
    assert not (usadas & set(pids)), "foto já usada em outra carga"
    assert all(len(p[2]) <= 90 for p in P)

    L = []
    w = L.append
    w("-- ============================================================")
    w("-- REPETECO — carga 9: banners com foto + 2 brechós de DEMONSTRAÇÃO de acessórios e câmeras")
    w("-- Gerado por scripts/gerar-carga-acessorios.py (não edite à mão). Rode depois da carga 8.")
    w("-- Pode ser repetido: nada duplica.")
    w("--")
    w("-- 1) Troca a capa desenhada (SVG da carga 8) por uma foto do Unsplash nos 17 brechós que a")
    w("--    receberam. Só onde a capa AINDA é aquele SVG: capa enviada pelo dono não é tocada.")
    w("--    Os logos não mudam.")
    w("-- 2) Cria Penduricalho (acessórios) e Clique Antigo (câmeras), FICTÍCIOS (origem 'demonstracao'),")
    w("--    com 42 e 11 peças. Fotos ilustrativas do Unsplash (licença Unsplash).")
    w("-- Para remover só os 2 brechós e as peças: supabase/carga/10_remover_acessorios.sql")
    w("-- ============================================================")
    w("")
    w("update public.brechos b set foto_capa = v.capa")
    w("  from (values")
    w(",\n".join(f"    ({q(s)}, {q(url(CAPA[r], 1600))})" for s, r in CAPAS.items()))
    w("  ) as v(slug, capa)")
    w(" where b.slug = v.slug and b.foto_capa = '/assets/img/brechos/capas/' || v.slug || '.svg';")
    w("")
    for b in BRECHOS:
        w("insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)")
        w(f"select {q(b['nome'])}, {q(b['slug'])}, {q(b['descricao'])}, 'São Paulo', {q(b['bairro'])}, {q(b['endereco'])}, {b['lat']}, {b['lng']}, 'fisica',")
        w(f"       {q(url(CAPA[b['capa']], 1600))}, {q(b['logo_url'])}, 'approved', 'demonstracao', null")
        w(f"where not exists (select 1 from public.brechos where slug = {q(b['slug'])});")
        w(f"update public.brechos set horarios = {q(json.dumps(b['horarios']))}::jsonb where slug = {q(b['slug'])} and horarios is null;")
        w("")
    w("-- Categorias: jsonb nas migrações do projeto, text[] em bancos montados de outro jeito.")
    w("do $cat$")
    w("declare")
    w("  v_tipo text := (select data_type from information_schema.columns where table_schema = 'public' and table_name = 'brechos' and column_name = 'categorias');")
    w("  r record;")
    w("begin")
    w("  for r in select * from (values")
    w(",\n".join(f"    ({q(b['slug'])}, {q(json.dumps(b['categorias'], ensure_ascii=False))})" for b in BRECHOS))
    w("  ) as c(slug, cats) loop")
    w("    if v_tipo = 'ARRAY' then")
    w("      update public.brechos set categorias = array(select jsonb_array_elements_text(r.cats::jsonb)) where slug = r.slug and (categorias is null or cardinality(categorias) = 0);")
    w("    else")
    w("      execute 'update public.brechos set categorias = $1::jsonb where slug = $2 and (categorias is null or categorias = ''[]''::jsonb)' using r.cats, r.slug;")
    w("    end if;")
    w("  end loop;")
    w("end $cat$;")
    w("")
    w("insert into public.publicacoes (brecho_id, titulo, descricao, imagem_url, thumb_url, imagens, alt_text, tipo, tamanho, preco, preco_original, condicao, estilo, genero, disponivel, status, created_at)")
    w("select b.id, t.titulo, t.descricao, 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=1400&q=80', 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=480&q=80',")
    w("  jsonb_build_array(jsonb_build_object('url', 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=1400&q=80', 'thumb_url', 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=480&q=80', 'alt', t.titulo||' — foto ilustrativa (Unsplash)', 'path', null, 'thumb_path', null)),")
    w("  t.titulo||' — foto ilustrativa (Unsplash)', t.tipo, t.tamanho, t.preco, t.preco_original, t.condicao, t.estilo, t.genero, true, 'publicado', now() - (t.ordem * interval '47 minutes')")
    w("from (values")
    rows = []
    for i, (ref, slug, titulo, tipo, tam, preco, orig, cond, estilo, gen, desc) in enumerate(P):
        rows.append(f"({i},{q(slug)},{q(titulo)},{q(desc + ' ' + MARCA)},{q(FOTO[ref])},{q(tipo)},{q(tam)}::text,{preco},{orig if orig else 'null'}::numeric,{q(cond)},{q(estilo)},{q(gen)})")
    w(",\n".join(rows))
    w(") as t(ordem, slug, titulo, descricao, pid, tipo, tamanho, preco, preco_original, condicao, estilo, genero)")
    w("join public.brechos b on b.slug = t.slug")
    w("where not exists (select 1 from public.publicacoes p where p.brecho_id = b.id and p.titulo = t.titulo);")
    out = ROOT / "supabase" / "carga" / "9_capas_e_acessorios.sql"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")

    slugs = ", ".join(q(b["slug"]) for b in BRECHOS)
    (ROOT / "supabase" / "carga" / "10_remover_acessorios.sql").write_text(f"""-- ============================================================
-- REPETECO — remove os 2 brechós de demonstração da carga 9 (e só isso)
-- Apaga as peças de demonstração deles (frase no fim da descrição) e os brechós,
-- se não tiverem outras peças. As capas com foto dos outros 17 brechós ficam.
-- ============================================================
delete from public.publicacoes p
using public.brechos b
where p.brecho_id = b.id and b.slug in ({slugs}) and b.origem = 'demonstracao'
  and p.descricao like '%{MARCA}';

delete from public.brechos b
where b.slug in ({slugs}) and b.origem = 'demonstracao'
  and not exists (select 1 from public.publicacoes p where p.brecho_id = b.id);
""", encoding="utf-8")
    por = {b["slug"]: sum(1 for p in P if p[1] == b["slug"]) for b in BRECHOS}
    print(f"{out.relative_to(ROOT)}: {len(CAPAS)} capas, peças {por}")


if __name__ == "__main__":
    main()
