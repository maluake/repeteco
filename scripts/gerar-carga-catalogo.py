#!/usr/bin/env python3
"""
REPETECO — gera supabase/carga/4_catalogo_brechos_y2k.sql

Novos brechós reais de SP (perfis da curadoria, com endereço e coordenadas
verificados) e um catálogo de peças com estética de brechó/Pinterest
(Y2K, streetwear, vintage, grunge). As fotos são do Unsplash (licença
Unsplash, uso livre) e são ILUSTRATIVAS: não são fotos do estoque real
das lojas — isso é dito na descrição e no texto alternativo de cada peça.
Cada peça tem duas fotos: a foto inteira e um detalhe (zoom na mesma foto,
feito pelo próprio servidor de imagens do Unsplash).

Uso: python3 scripts/gerar-carga-catalogo.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "supabase" / "carga" / "4_catalogo_brechos_y2k.sql"
U = "https://images.unsplash.com/"


def foto(pid, w):
    return f"{U}{pid}?auto=format&fit=crop&w={w}&q=80"


def detalhe(pid, fx, fy, w=1000, h=1250):
    return f"{U}{pid}?auto=format&fit=crop&crop=focalpoint&fp-x={fx}&fp-y={fy}&fp-z=2.2&w={w}&h={h}&q=80"


# ---------------------------------------------------------------- brechós
# Endereços conferidos em mais de uma fonte; coordenadas do OpenStreetMap
# (Nominatim) para o próprio endereço/estabelecimento.
BRECHOS = [
    dict(
        slug="fugaz-vintage", nome="Fugaz Vintage", bairro="República", cidade="São Paulo",
        endereco="Avenida São Luís, 187 (Galeria Metrópole)", cep="01046001",
        endereco_formatado="Galeria Metrópole, Avenida São Luís, 187, República, São Paulo - SP, 01046-001",
        lat=-23.5462385, lng=-46.6424088,
        categorias=["brechó", "moda vintage", "luxo"], instagram=None, site="https://www.fugazvintage.com.br",
        modalidade="ambos", loja="https://www.fugazvintage.com.br",
        horario=None,
        horarios=[None] + [{"abre": "11:00", "fecha": "19:00"}] * 6,
        capa="photo-1445205170230-053b83016050", logo="/assets/img/brechos/fugaz-vintage.svg",
        descricao=("Garimpo de grife no coração do centro: peças vintage autenticadas dos anos 80 ao início dos 2000, "
                   "de alfaiataria marcante a bolsas e acessórios de assinatura, dentro da Galeria Metrópole. "
                   "Também vende pelo e-commerce próprio. Logo, capa e fotos das peças são ilustrativos (não oficiais)."),
        fontes="ma.to/venue/fugazvintage; metropoles.com (Galeria Metrópole); OpenStreetMap",
    ),
    dict(
        slug="brecho-vertical", nome="Brechó Vertical", bairro="República", cidade="São Paulo",
        endereco="Rua Dom José de Barros, 337 (Edifício Santa Victoria)", cep="01038100",
        endereco_formatado="Rua Dom José de Barros, 337, República, São Paulo - SP, 01038-100",
        lat=-23.5432070, lng=-46.6392775,
        categorias=["brechó", "moda vintage", "calçados"], instagram=None, site=None,
        modalidade="fisica", loja=None,
        horario="O horário pode variar de loja para loja dentro do prédio.",
        horarios=[None] + [{"abre": "11:00", "fecha": "19:00"}] * 6,
        capa="photo-1576871337622-98d48d1cf531", logo="/assets/img/brechos/brecho-vertical.svg",
        descricao=("Um prédio inteiro de garimpo perto da Galeria do Rock: seis andares de brechós independentes, cada um "
                   "com sua curadoria — streetwear, camisetas de banda, jeans largos, tênis e achados dos anos 90 e 2000. "
                   "Logo, capa e fotos das peças são ilustrativos (não oficiais)."),
        fontes="saopaulosecreto.com/en/brecho-vertical-sp-en; catracalivre.com.br (guia de brechós); OpenStreetMap (nº 337)",
    ),
    dict(
        slug="enjoei-frei-caneca", nome="Enjoei — Loja Frei Caneca", bairro="Consolação", cidade="São Paulo",
        endereco="Rua Frei Caneca, 645 (loja 02)", cep="01305100",
        endereco_formatado="Rua Frei Caneca, 645, loja 02, Consolação, São Paulo - SP, 01305-100",
        lat=-23.5539274, lng=-46.6533402,
        categorias=["brechó", "calçados", "luxo"], instagram="enjoei_freicaneca", site="https://www.enjoei.com.br",
        modalidade="ambos", loja="https://www.enjoei.com.br",
        horario="Para vender peças, agende a avaliação pelo site.",
        horarios=[None] + [{"abre": "10:30", "fecha": "19:30"}] * 5 + [{"abre": "10:30", "fecha": "18:00"}],
        capa="photo-1567401893414-76b7b1e5a7a5", logo="/assets/img/brechos/enjoei-frei-caneca.svg",
        descricao=("Loja física do brechó online Enjoei na Frei Caneca, a primeira da rede com araras femininas e "
                   "masculinas: marcas desejo, tênis, jaquetas e achados com curadoria. Aceita peças para avaliação com "
                   "agendamento pelo site. Logo, capa e fotos das peças são ilustrativos (não oficiais)."),
        fontes="enjoei.com.br/c/lojas-fisicas; instagram.com/enjoei_freicaneca; oresumodamoda.com.br (ago/2024); OpenStreetMap (loja mapeada)",
    ),
]

# --------------------------------------------------------------- peças
# (brechó, título, tipo, tamanho, preço, preço original, condição, estilo,
#  gênero, foto Unsplash, foco do detalhe (x, y), descrição, legenda do detalhe)
P = [
    ("fugaz-vintage", "Jaqueta de couro preta oversized", "jaqueta", "G", 389, None, "otimo", "grunge", "unissex",
     "photo-1551028719-00167b16eac5", (0.5, 0.42),
     "Couro preto encorpado, modelagem ampla de ombro caído e zíperes metálicos. A jaqueta que fecha qualquer look grunge — por cima de vestido, de baby tee ou de moletom.",
     "zíper e gola"),
    ("fugaz-vintage", "Bolsa matelassê preta com corrente", "bolsa", "Único", 520, 640, "otimo", "vintage", "feminino",
     "photo-1548036328-c9fa89d128fa", (0.5, 0.45),
     "Couro matelassê em chevron, alça de corrente dourada e fecho metálico. Cabe celular, carteira e batom. Marca não verificada pelo Repeteco.",
     "matelassê e fecho"),
    ("fugaz-vintage", "Bolsa vintage textura croco bordô", "bolsa", "Único", 260, None, "bom", "vintage", "feminino",
     "photo-1575032617751-6ddec2089882", (0.55, 0.62),
     "Bolsa estruturada em textura croco cor de vinho, fecho dourado trabalhado. Pequenas marcas de uso na alça.",
     "fecho dourado"),
    ("fugaz-vintage", "Vestido rodado vermelho anos 80", "vestido", "M", 180, None, "otimo", "anos-80", "feminino",
     "photo-1572804013309-59a88b7e92f1", (0.5, 0.62),
     "Vermelho com florzinhas, saia godê que gira e cinto largo de fivela quadrada. Puro anos 80, pede bota ou tênis branco.",
     "estampa e cinto"),
    ("fugaz-vintage", "Trench coat caramelo com faixa", "casaco", "M", 340, None, "otimo", "classico", "feminino",
     "photo-1539533018447-63fcce2678e3", (0.5, 0.42),
     "Trench longo em tom caramelo, lapela larga e faixa na cintura. Clássico que atravessa décadas.",
     "lapela e faixa"),
    ("fugaz-vintage", "Óculos redondo retrô dourado", "oculos", "Único", 95, None, "otimo", "vintage", "unissex",
     "photo-1511499767150-a48a237f0083", (0.5, 0.48),
     "Armação redonda fina em metal dourado e lentes verde-escuras. Estilo anos 70, vai com tudo.",
     "armação e lente"),
    ("fugaz-vintage", "Scarpin floral estampado", "sapato", "37", 150, 190, "bom", "festa", "feminino",
     "photo-1543163521-1bf539c55dd2", (0.5, 0.62),
     "Scarpin de bico fino com estampa floral azul e vermelha, salto agulha. Leve desgaste na sola.",
     "estampa floral"),
    ("brecho-vertical", "Baby tee caveira paz e amor", "camiseta", "P", 55, None, "bom", "y2k", "feminino",
     "photo-1503342217505-b0a15ec3261c", (0.48, 0.55),
     "Baby tee preta curtinha com a mão de caveira fazendo paz e amor. Y2K de raiz: com jeans de cintura baixa e cinto de ilhós.",
     "estampa"),
    ("brecho-vertical", "Camiseta oversized preta caveira", "camiseta", "G", 70, None, "bom", "streetwear", "unissex",
     "photo-1503341504253-dff4815485f1", (0.5, 0.35),
     "Camiseta preta larga com a mesma mão de caveira, agora em versão oversized. Algodão grosso, gola firme.",
     "estampa e gola"),
    ("brecho-vertical", "Calça jeans baggy lavagem clara", "calca", "40", 120, None, "otimo", "streetwear", "unissex",
     "photo-1582552938357-32b906df40cb", (0.5, 0.55),
     "Jeans azul-claro de perna larga e barra que cai sobre o tênis, com rasgos discretos no joelho. Cintura 40.",
     "barra e tênis"),
    ("brecho-vertical", "Jeans destroyed com patches", "calca", "38", 110, None, "marcas", "grunge", "feminino",
     "photo-1541099649105-f69ad21f3246", (0.45, 0.4),
     "Jeans skinny lavado, rasgado e personalizado com patches bordados. Marcas de uso que fazem parte do charme.",
     "patches bordados"),
    ("brecho-vertical", "Tênis de lona bordô com faixa", "tenis", "39", 140, None, "bom", "streetwear", "unissex",
     "photo-1525966222134-fcfa99b8ae77", (0.55, 0.5),
     "Clássico de skate em lona bordô com faixa lateral branca e sola vulcanizada. Cadarço novo.",
     "faixa lateral"),
    ("brecho-vertical", "Tênis chunky colorido", "tenis", "41", 230, None, "otimo", "y2k", "unissex",
     "photo-1595341888016-a392ef81b7de", (0.6, 0.55),
     "Tênis de solado alto em camadas, com recortes em azul-petróleo, laranja e branco. Dad shoe dos anos 2000.",
     "solado em camadas"),
    ("brecho-vertical", "Camiseta gráfica Original off-white", "camiseta", "M", 65, None, "otimo", "streetwear", "unissex",
     "photo-1576566588028-4147f3842f27", (0.5, 0.55),
     "Off-white com estampa gráfica azul de gatinho da sorte e letreiro ORIGINAL. Modelagem reta.",
     "estampa gráfica"),
    ("enjoei-frei-caneca", "Conjunto moletom cropped amarelo", "blusa", "P", 120, 160, "otimo", "streetwear", "feminino",
     "photo-1515886657613-9f3515b0c78f", (0.5, 0.35),
     "Moletom cropped com capuz e calça jogger no mesmo amarelo-ovo. Felpado por dentro, conjunto completo.",
     "capuz e cós"),
    ("enjoei-frei-caneca", "Jaqueta puffer amarela", "jaqueta", "M", 210, None, "otimo", "y2k", "feminino",
     "photo-1548624313-0396c75e4b1a", (0.45, 0.45),
     "Puffer amarela volumosa de ombro caído. Combina com top preto, óculos coloridos e muita atitude.",
     "acolchoado"),
    ("enjoei-frei-caneca", "Calça wide leg listrada", "calca", "38", 140, None, "otimo", "y2k", "feminino",
     "photo-1509631179647-0177331693ae", (0.5, 0.7),
     "Wide leg de cintura alta em listras pretas e brancas, tecido com caimento. Alonga a silhueta.",
     "listras"),
    ("enjoei-frei-caneca", "Saia plissada midi rosé", "saia", "M", 95, None, "otimo", "romantico", "feminino",
     "photo-1577900232427-18219b9166a0", (0.5, 0.45),
     "Plissada leve em rosé, comprimento midi e cintura com elástico. Com regata e tênis, vira look de dia.",
     "plissado"),
    ("enjoei-frei-caneca", "Saia rodada preta curta", "saia", "36", 75, None, "otimo", "classico", "feminino",
     "photo-1583496661160-fb5886a0aaaa", (0.5, 0.72),
     "Saia curta de pregas, preta, com volume na barra. Fica ótima com camisa listrada por dentro.",
     "pregas"),
    ("enjoei-frei-caneca", "Tênis plataforma tons pastel", "tenis", "37", 260, None, "otimo", "y2k", "feminino",
     "photo-1595950653106-6c9ebd614d3a", (0.5, 0.55),
     "Plataforma de couro com recortes em lilás, amarelo, azul e rosa-bebê. Quase sem uso.",
     "recortes pastel"),
    ("enjoei-frei-caneca", "Jaqueta de couro caramelo", "jaqueta", "G", 330, None, "bom", "vintage", "masculino",
     "photo-1614252369475-531eba835eb1", (0.55, 0.55),
     "Couro caramelo com gola de padre e recortes acolchoados no ombro. Couro macio, com pátina de uso.",
     "gola e recortes"),
    ("enjoei-frei-caneca", "Tênis de couro caramelo", "tenis", "42", 280, 350, "otimo", "streetwear", "masculino",
     "photo-1549298916-b41d501d3772", (0.5, 0.5),
     "Cano baixo em nobuck caramelo com detalhes em couro e solado branco. Clássico do streetwear.",
     "nobuck e ilhoses"),
    ("capricho-a-toa", "Camisa estampada de botão", "camisa", "M", 75, None, "otimo", "anos-90", "unissex",
     "photo-1596755094514-f87e34085b2c", (0.5, 0.4),
     "Camisa de botão em chambray azul com estampa miúda de corações. Manga 3/4, usada aberta ou amarrada.",
     "estampa miúda"),
    ("capricho-a-toa", "Calça jogger rosé", "calca", "P", 85, None, "otimo", "casual", "feminino",
     "photo-1594633312681-425c7b97ccd1", (0.5, 0.35),
     "Jogger fluida em rosé com bolsos-faca e punho na barra. Conforto que vai bem com salto ou tênis.",
     "bolsos"),
    ("capricho-a-toa", "Short jeans destroyed cintura alta", "shorts", "38", 60, None, "bom", "y2k", "feminino",
     "photo-1591195853828-11db59a44f6b", (0.5, 0.5),
     "Short jeans clarinho de cintura alta com rasgos e barra dobrada. Verão o ano inteiro.",
     "lavagem e rasgos"),
    ("capricho-a-toa", "Gorros de tricô coloridos", "chapeu", "Único", 35, None, "otimo", "casual", "unissex",
     "photo-1576871337632-b9aef4c17ab9", (0.55, 0.75),
     "Gorro de tricô canelado com barra dobrada. Valor por unidade: rosa, amarelo, verde ou preto.",
     "tricô canelado"),
    ("b-luxo-vintage", "Bolsa de mão laranja estruturada", "bolsa", "Único", 480, None, "otimo", "classico", "feminino",
     "photo-1584917865442-de89df76afd3", (0.5, 0.35),
     "Bolsa de mão estruturada em couro laranja, alça superior e fecho metálico. Marca não verificada pelo Repeteco.",
     "alça e fecho"),
    ("b-luxo-vintage", "Bolsa baguete rosa com corrente", "bolsa", "Único", 290, None, "otimo", "y2k", "feminino",
     "photo-1566150905458-1bf1fc113f0d", (0.48, 0.4),
     "Baguete rosa com faixas em amarelo e branco e alça de corrente. A bolsinha mais anos 2000 do catálogo.",
     "corrente e faixas"),
    ("b-luxo-vintage", "Sapato monk strap de couro", "sapato", "41", 260, None, "otimo", "classico", "masculino",
     "photo-1533867617858-e7b97e060509", (0.5, 0.62),
     "Monk strap de fivela dupla em couro marrom, solado de couro. Alternativa elegante ao mocassim.",
     "fivelas"),
    ("minha-avo-tinha", "Poncho de crochê off-white", "tricot", "Único", 90, None, "otimo", "boho", "feminino",
     "photo-1434389677669-e08b4cac3105", (0.5, 0.7),
     "Poncho de crochê feito à mão, off-white, com franjas. Por cima de regata ou vestido, puro boho.",
     "franjas"),
    ("minha-avo-tinha", "Colar de lua com corrente dourada", "bijuteria", "Único", 45, None, "otimo", "boho", "feminino",
     "photo-1599643478518-a784e5dc4c8f", (0.55, 0.82),
     "Corrente dupla dourada com pingente de lua crescente cravejado e pedra azul. Para sobrepor.",
     "pingente de lua"),
    ("minha-avo-tinha", "Cachecol xadrez de lã", "acessorio", "Único", 50, None, "bom", "grunge", "unissex",
     "photo-1520903920243-00d872a2d1c9", (0.45, 0.3),
     "Cachecol de lã em xadrez marrom e preto, franja curta. Leves bolinhas de uso.",
     "xadrez"),
]

ESTILO_LABEL = {"y2k": "Y2K", "streetwear": "streetwear", "grunge": "grunge", "vintage": "vintage", "anos-80": "anos 80",
                "anos-90": "anos 90", "classico": "clássico", "festa": "festa", "romantico": "romântico", "casual": "casual", "boho": "boho"}


def q(v):
    if v is None:
        return "null"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def main():
    assert len({p[9] for p in P}) == len(P), "foto repetida entre peças"
    assert len({b["capa"] for b in BRECHOS} | {p[9] for p in P}) == len(P) + len(BRECHOS), "capa repetida"
    L = []
    w = L.append
    w("-- ============================================================")
    w("-- REPETECO — carga 4: novos brechós reais de SP + catálogo Y2K / streetwear / vintage")
    w("-- Gerado por scripts/gerar-carga-catalogo.py (não edite à mão).")
    w("-- Rode DEPOIS da v11. Cole ESTE ARQUIVO INTEIRO no SQL Editor e clique em Run.")
    w("-- Pode ser repetido: brechó (mesmo slug) e peça (mesmo título no mesmo brechó)")
    w("-- não são duplicados. Não apaga nem altera nenhum dado existente.")
    w("--")
    w(f"-- {len(BRECHOS)} brechós novos (origem 'curadoria', aprovados, sem conta responsável) e")
    w(f"-- {len(P)} peças, distribuídas entre eles e três brechós que já existem no banco")
    w("-- (capricho-a-toa, b-luxo-vintage, minha-avo-tinha; peças desses três só entram se o brechó existir).")
    w("--")
    w("-- Fotos: Unsplash (licença Unsplash, uso livre). São ILUSTRATIVAS, não do estoque real das lojas;")
    w("-- a descrição e o texto alternativo de cada peça dizem isso. Logos e capas dos brechós também são")
    w("-- ilustrativos (monogramas em assets/img/brechos/), não as marcas oficiais.")
    w("-- Fontes dos endereços:")
    for b in BRECHOS:
        w(f"--   {b['nome']}: {b['fontes']}")
    w("-- Para remover só o que esta carga criou: supabase/carga/5_remover_catalogo.sql")
    w("-- ============================================================")
    w("")
    for b in BRECHOS:
        w(f"insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, endereco_formatado, cep, latitude, longitude, instagram, site, horario, modalidade, loja_online_url, foto_capa, logo_url, status, origem, user_id)")
        w(f"select {q(b['nome'])}, {q(b['slug'])}, {q(b['descricao'])}, {q(b['cidade'])}, {q(b['bairro'])}, {q(b['endereco'])}, {q(b['endereco_formatado'])}, {q(b['cep'])}, {b['lat']}, {b['lng']},")
        w(f"       {q(b['instagram'])}, {q(b['site'])}, {q(b['horario'])}, {q(b['modalidade'])}, {q(b['loja'])},")
        w(f"       {q(foto(b['capa'], 1600))}, {q(b['logo'])}, 'approved', 'curadoria', null")
        w(f"where not exists (select 1 from public.brechos where slug = {q(b['slug'])});")
        # horários por dia (v11): só grava se a coluna existir e ainda estiver vazia
        w(f"update public.brechos set horarios = {q(json.dumps(b['horarios']))}::jsonb where slug = {q(b['slug'])} and horarios is null;")
        w("")
    # categorias: jsonb nas migrações do projeto, text[] em bancos criados de outro jeito.
    # O bloco abaixo confere o tipo da coluna no banco e grava no formato certo.
    w("-- Categorias: a coluna é jsonb nas migrações do projeto, mas pode ser text[] em bancos")
    w("-- montados de outro jeito; o bloco abaixo confere o tipo e grava no formato certo.")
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
    w("select b.id, t.titulo, t.descricao, t.imagem_url, t.thumb_url, t.imagens::jsonb, t.alt_text, t.tipo, t.tamanho, t.preco, t.preco_original, t.condicao, t.estilo, t.genero,")
    w("       true, 'publicado', now() - (t.ordem * interval '97 minutes')")
    w("from (values")
    rows = []
    for i, (slug, titulo, tipo, tam, preco, orig, cond, estilo, gen, pid, (fx, fy), desc, det) in enumerate(P):
        alt = f"{titulo} — foto ilustrativa (Unsplash)"
        alt_det = f"Detalhe: {det} — {titulo}, foto ilustrativa (Unsplash)"
        imagens = [
            {"url": foto(pid, 1400), "thumb_url": foto(pid, 480), "alt": alt, "path": None, "thumb_path": None},
            {"url": detalhe(pid, fx, fy), "thumb_url": detalhe(pid, fx, fy, 480, 600), "alt": alt_det, "path": None, "thumb_path": None},
        ]
        descricao = f"{desc} Estilo {ESTILO_LABEL.get(estilo, estilo)}. Foto ilustrativa (Unsplash), não do estoque real."
        assert len(titulo) <= 90 and len(descricao) <= 1200 and len(alt) <= 240
        rows.append(f"  ({i}, {q(slug)}, {q(titulo)}, {q(descricao)}, {q(foto(pid, 1400))}, {q(foto(pid, 480))}, {q(json.dumps(imagens, ensure_ascii=False))}, {q(alt)}, "
                    f"{q(tipo)}, {q(tam)}, {preco}, {q(orig) if orig else 'null::numeric'}, {q(cond)}, {q(estilo)}, {q(gen)})")
    w(",\n".join(rows))
    w(") as t(ordem, slug, titulo, descricao, imagem_url, thumb_url, imagens, alt_text, tipo, tamanho, preco, preco_original, condicao, estilo, genero)")
    w("join public.brechos b on b.slug = t.slug")
    w("where not exists (select 1 from public.publicacoes p where p.brecho_id = b.id and p.titulo = t.titulo);")
    w("")
    w("-- Conferência: quantas peças de cada brechó vieram desta carga")
    w("select b.nome, count(p.*) as pecas_ilustrativas from public.brechos b join public.publicacoes p on p.brecho_id = b.id")
    w("where p.descricao like '%Foto ilustrativa (Unsplash), não do estoque real.' group by b.nome order by b.nome;")
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")

    rem = ROOT / "supabase" / "carga" / "5_remover_catalogo.sql"
    rem.write_text("""-- ============================================================
-- REPETECO — remove o que a carga 4 criou (e só isso)
-- Apaga as peças ilustrativas (identificadas pela frase no fim da descrição)
-- e os três brechós da curadoria criados pela carga 4, se não tiverem
-- outras peças. Não mexe em nenhum outro brechó, peça ou conta.
-- ============================================================
delete from public.publicacoes
where descricao like '%Foto ilustrativa (Unsplash), não do estoque real.';

delete from public.brechos b
where b.slug in (""" + ", ".join(q(b["slug"]) for b in BRECHOS) + """)
  and b.origem = 'curadoria'
  and not exists (select 1 from public.publicacoes p where p.brecho_id = b.id);
""", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(BRECHOS)} brechós, {len(P)} peças")


if __name__ == "__main__":
    main()
