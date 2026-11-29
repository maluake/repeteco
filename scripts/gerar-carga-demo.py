#!/usr/bin/env python3
"""
REPETECO — gera supabase/carga/6_brechos_demo_garimpo.sql e 7_remover_brechos_demo.sql

5 brechós FICTÍCIOS de demonstração (origem 'demonstracao': a página de cada um
já avisa que é um acervo de demonstração e que as peças não estão à venda) e
50 peças com estética de brechó/Pinterest (Y2K, streetwear, grunge, vintage),
a maioria abaixo de R$ 100.

Fotos: Unsplash (licença Unsplash, uso livre), escolhidas uma a uma por terem
cara de foto do dia a dia (cabide, arara, cama, roupa no corpo na rua).
Os ids vêm das listas numeradas em scripts/dados/ — a peça aponta para o
NÚMERO conferido visualmente, não para um id digitado à mão.

Uso: python3 scripts/gerar-carga-demo.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DADOS = ROOT / "scripts" / "dados"
LOTE = {k: [l.strip() for l in (DADOS / f"unsplash-lote-{k}.txt").read_text().splitlines() if l.strip()] for k in ("a", "b")}
MARCA = "Peça de demonstração — foto ilustrativa (Unsplash)."


def pid(ref):  # "b032" -> id da linha 32 do lote b
    return LOTE[ref[0]][int(ref[1:]) - 1]


def foto(ref, w):
    return f"https://images.unsplash.com/{pid(ref)}?auto=format&fit=crop&w={w}&q=80"


SEMANA = lambda abre, fecha, sab=None: [None] + [{"abre": abre, "fecha": fecha}] * 5 + [sab or {"abre": abre, "fecha": fecha}]

BRECHOS = [
    dict(slug="arara-baixa", nome="Arara Baixa", bairro="Bom Retiro", lat=-23.5339579, lng=-46.6372165,
         endereco="Região da Rua José Paulino (endereço de demonstração)",
         categorias=["brechó", "calçados"], capa="b019", logo="/assets/img/brechos/arara-baixa.svg",
         horarios=SEMANA("09:00", "18:00", {"abre": "09:00", "fecha": "15:00"}),
         descricao=("Garimpo de streetwear com preço de feira no Bom Retiro: moletons, calças de moletom, bonés, "
                    "corta-ventos e tênis, quase tudo abaixo de R$ 100. Arara baixa, preço baixo. "
                    "Perfil de demonstração do Repeteco.")),
    dict(slug="cabide-torto", nome="Cabide Torto", bairro="Barra Funda", lat=-23.5280912, lng=-46.6613881,
         endereco="Região da Rua Barra Funda (endereço de demonstração)",
         categorias=["brechó", "moda vintage", "calçados"], capa="b111", logo="/assets/img/brechos/cabide-torto.svg",
         horarios=SEMANA("12:00", "20:00"),
         descricao=("Brechó alternativo na Barra Funda: flanela xadrez, couro gasto, coturno, camiseta de banda e "
                    "tudo o que o grunge e o indie sleaze pedem. Nada aqui fica reto no cabide. "
                    "Perfil de demonstração do Repeteco.")),
    dict(slug="bau-milenio", nome="Baú Milênio", bairro="Liberdade", lat=-23.5609580, lng=-46.6348500,
         endereco="Região da Rua Galvão Bueno (endereço de demonstração)",
         categorias=["brechó", "moda vintage"], capa="b026", logo="/assets/img/brechos/bau-milenio.svg",
         horarios=SEMANA("11:00", "19:00"),
         descricao=("Cápsula do tempo dos anos 2000 na Liberdade: croppeds, saias de tênis, moletons estampados, "
                    "animal print e tênis coloridos. Curadoria Y2K para montar o look do Pinterest gastando pouco. "
                    "Perfil de demonstração do Repeteco.")),
    dict(slug="garimpo-lado-b", nome="Garimpo Lado B", bairro="Pinheiros", lat=-23.5672121, lng=-46.6936385,
         endereco="Região da Rua Teodoro Sampaio (endereço de demonstração)",
         categorias=["brechó", "moda vintage"], capa="b011", logo="/assets/img/brechos/garimpo-lado-b.svg",
         horarios=SEMANA("10:00", "19:00"),
         descricao=("O lado B do guarda-roupa: tricôs da vovó, vestidos de poá, camurça setentinha, listras e bolsas "
                    "de couro em Pinheiros. Vintage de verdade, com preço de garimpo. "
                    "Perfil de demonstração do Repeteco.")),
    dict(slug="sobe-a-barra", nome="Sobe a Barra", bairro="Santa Cecília", lat=-23.5397124, lng=-46.6488338,
         endereco="Região da Rua Sebastião Pereira (endereço de demonstração)",
         categorias=["brechó", "moda vintage"], capa="b039", logo="/assets/img/brechos/sobe-a-barra.svg",
         horarios=SEMANA("10:00", "19:00", {"abre": "10:00", "fecha": "16:00"}),
         descricao=("Especialista em jeans em Santa Cecília: retas, largas, desbotadas, bermudas e jaquetas, com "
                    "ajuste de barra na hora. E básicos de algodão para combinar. "
                    "Perfil de demonstração do Repeteco.")),
]

# (foto, brechó, título, tipo, tamanho, preço, preço original, condição, estilo, gênero, descrição)
P = [
    ("b032", "arara-baixa", "Moletom cinza com capuz", "blusa", "M", 69, None, "bom", "streetwear", "unissex",
     "Cinza mescla, capuz com cordão e bolso canguru. Felpado por dentro, punhos firmes."),
    ("b044", "arara-baixa", "Moletom verde-oliva com capuz", "blusa", "G", 79, None, "otimo", "streetwear", "unissex",
     "Verde-oliva com cordão grosso e modelagem larga. Vai bem com calça preta e boné."),
    ("b122", "arara-baixa", "Calça de moletom cinza", "calca", "M", 59, None, "bom", "streetwear", "unissex",
     "Moletom cinza com elástico na cintura e na barra, caimento folgado. Pede um tênis de cano alto."),
    ("b009", "arara-baixa", "Calça de moletom azul", "calca", "P", 45, None, "otimo", "casual", "feminino",
     "Azul acinzentado, cintura alta com elástico e bolsos laterais. Macia e quase sem uso."),
    ("b097", "arara-baixa", "Corta-vento colorido anos 90", "jaqueta", "G", 119, None, "bom", "streetwear", "unissex",
     "Corta-vento leve com recortes em preto, amarelo e azul. Zíper funcionando, leve desbotado."),
    ("b048", "arara-baixa", "Bucket hat bege", "chapeu", "Único", 35, None, "otimo", "streetwear", "unissex",
     "Bucket de sarja bege, aba macia. Combina com moletom preto e jeans largo."),
    ("b095", "arara-baixa", "Boné cinza lavado", "chapeu", "Único", 25, None, "bom", "streetwear", "unissex",
     "Boné de algodão com lavagem estonada e regulagem atrás."),
    ("b112", "arara-baixa", "Tênis de tela cinza", "tenis", "41", 129, 160, "bom", "esportivo", "unissex",
     "Tênis de malha cinza com sola de borracha e detalhe neon. Pouco uso, solado inteiro."),
    ("b016", "arara-baixa", "Camiseta verde-musgo básica", "camiseta", "M", 29, None, "otimo", "casual", "unissex",
     "Algodão grosso verde-musgo, gola redonda reforçada. Básica que vai com tudo."),
    ("b025", "arara-baixa", "Jaqueta utilitária verde", "jaqueta", "M", 99, None, "bom", "workwear", "unissex",
     "Sarja verde-militar com bolsos grandes na frente. Por cima de moletom fica perfeita."),

    ("b068", "cabide-torto", "Camisa xadrez de flanela", "camisa", "G", 59, None, "bom", "grunge", "unissex",
     "Flanela xadrez preto e cinza, bolsos no peito. Usada aberta por cima de camiseta, puro anos 90."),
    ("b015", "cabide-torto", "Jaqueta de couro preta biker", "jaqueta", "M", 189, 240, "bom", "grunge", "unissex",
     "Couro preto com zíper diagonal e gola de lapela. Couro amaciado pelo uso, forro inteiro."),
    ("b018", "cabide-torto", "Camiseta vermelha gráfica", "camiseta", "M", 45, None, "bom", "grunge", "unissex",
     "Vermelha com letreiro em preto e dourado. Fica ótima com jaqueta oversized e óculos redondo."),
    ("b038", "cabide-torto", "Camiseta com estampa nas costas", "camiseta", "G", 39, None, "bom", "streetwear", "masculino",
     "Branca com desenho de traço fino nas costas. Algodão macio, levemente amarelado na gola."),
    ("b100", "cabide-torto", "Jaqueta aviador com pelúcia", "jaqueta", "G", 159, None, "bom", "grunge", "masculino",
     "Couro sintético preto com gola e punhos de pelúcia. Volumosa e quentinha."),
    ("b107", "cabide-torto", "Anoraque verde-musgo", "jaqueta", "G", 89, None, "bom", "workwear", "masculino",
     "Tecido impermeável verde-musgo, capuz e bolsos com lapela. Para os dias de garoa."),
    ("b003", "cabide-torto", "Bota de couro marrom com cadarço", "bota", "40", 139, None, "bom", "grunge", "unissex",
     "Bota de cano curto em couro marrom, cadarço e solado tratorado. Marcas de uso no bico."),
    ("b041", "cabide-torto", "Calça jeans reta lavagem escura", "calca", "40", 69, None, "bom", "grunge", "unissex",
     "Jeans escuro de perna reta, cintura média. Desbotado natural nos bolsos."),
    ("a023", "cabide-torto", "Jaqueta bomber laranja", "jaqueta", "M", 89, None, "otimo", "anos-90", "unissex",
     "Bomber de nylon laranja-queimado, punhos canelados e bolso na manga."),
    ("b055", "cabide-torto", "Colar de correntes douradas", "bijuteria", "Único", 25, None, "otimo", "grunge", "feminino",
     "Duas correntes finas douradas, uma com pingente. Para usar sobrepostas."),

    ("b001", "bau-milenio", "Moletom vermelho estampado", "blusa", "M", 69, None, "otimo", "y2k", "feminino",
     "Vermelho com estampa branca no peito, modelagem larga. Usado como vestidinho com bota."),
    ("b102", "bau-milenio", "Cropped de tricô cinza", "blusa", "P", 49, None, "otimo", "y2k", "feminino",
     "Tricô canelado cinza, gola alta e comprimento cropped. Com jeans de cintura baixa, é Y2K puro."),
    ("b117", "bau-milenio", "Saia de tênis plissada branca", "saia", "P", 45, None, "otimo", "y2k", "feminino",
     "Mini saia plissada branca com short por baixo. Combina com jaqueta jeans e meia branca."),
    ("b113", "bau-milenio", "Camisa bordada cropped", "camisa", "M", 55, None, "otimo", "romantico", "feminino",
     "Camisa branca com florzinhas bordadas, usada amarrada na cintura."),
    ("b085", "bau-milenio", "Blusa ombro a ombro listrada", "blusa", "P", 39, None, "bom", "y2k", "feminino",
     "Listras pretas e brancas, decote ombro a ombro com babado."),
    ("b021", "bau-milenio", "Camisa de botão animal print", "camisa", "G", 59, None, "bom", "y2k", "unissex",
     "Estampa de onça em tons de marrom, manga curta e tecido fluido."),
    ("b091", "bau-milenio", "Moletom rosa claro", "blusa", "M", 59, None, "bom", "y2k", "unissex",
     "Moletom gola careca rosa-bebê. Com jeans rasgado e tênis branco."),
    ("b088", "bau-milenio", "Tênis rosa e lilás anos 2000", "tenis", "37", 149, 190, "otimo", "y2k", "feminino",
     "Tênis com câmara de ar, recortes em rosa-chiclete, lilás e azul. Quase sem uso."),
    ("b022", "bau-milenio", "Carteira caramelo de couro", "acessorio", "Único", 35, None, "bom", "vintage", "unissex",
     "Carteira de couro caramelo com fecho de pressão e divisórias."),
    ("b087", "bau-milenio", "Blusa de renda off-white", "blusa", "M", 45, None, "otimo", "romantico", "feminino",
     "Renda delicada off-white, manga longa. Por baixo de colete ou sozinha com top."),

    ("b008", "garimpo-lado-b", "Vestido de poá vermelho", "vestido", "M", 89, None, "otimo", "vintage", "feminino",
     "Vermelho com bolinhas brancas, manga bufante e fenda lateral. Leve e com movimento."),
    ("b004", "garimpo-lado-b", "Suéter chevron caramelo", "tricot", "M", 79, None, "bom", "anos-70", "feminino",
     "Tricô com desenho em chevron caramelo e off-white. Setentinha, combina com bota."),
    ("b012", "garimpo-lado-b", "Cardigã off-white de tricô", "tricot", "M", 65, None, "otimo", "vintage", "feminino",
     "Cardigã de tricô grosso off-white, bolsos e botões de madeira."),
    ("b075", "garimpo-lado-b", "Suéter de tricô creme", "tricot", "G", 59, None, "otimo", "vintage", "unissex",
     "Tricô trançado creme, gola careca e punhos canelados. Daqueles que duram décadas."),
    ("b083", "garimpo-lado-b", "Jaqueta de camurça caramelo", "jaqueta", "M", 149, None, "bom", "anos-70", "unissex",
     "Camurça caramelo com corte reto e botões de pressão. Pequenas marcas de uso nas mangas."),
    ("b123", "garimpo-lado-b", "Chemise listrada azul", "vestido", "M", 69, None, "otimo", "casual", "feminino",
     "Vestido chemise em listras azuis e brancas, com cinto do mesmo tecido."),
    ("b127", "garimpo-lado-b", "Camiseta listrada marinho", "camiseta", "M", 35, None, "otimo", "casual", "unissex",
     "Listras marinho e branco, malha leve. Clássico francês de arara."),
    ("b047", "garimpo-lado-b", "Moletom laranja gola careca", "blusa", "M", 55, None, "bom", "anos-90", "unissex",
     "Laranja vibrante, felpado e de modelagem reta. Com jeans claro fica lindo."),
    ("a070", "garimpo-lado-b", "Bolsa de couro verde-petróleo", "bolsa", "Único", 119, None, "otimo", "vintage", "feminino",
     "Bolsa estruturada verde-petróleo com fecho dourado e alça de mão."),
    ("b017", "garimpo-lado-b", "Regatas de alcinha (kit com 3)", "blusa", "P", 39, None, "otimo", "minimalista", "feminino",
     "Três regatas de alcinha em preto, cinza e branco. Valor pelo kit."),

    ("b046", "sobe-a-barra", "Bermuda jeans desfiada", "shorts", "40", 49, None, "bom", "streetwear", "unissex",
     "Bermuda jeans lavagem média com barra desfiada. Escolha o tom na arara."),
    ("b024", "sobe-a-barra", "Jaqueta jeans desbotada", "jaqueta", "M", 89, None, "bom", "anos-90", "unissex",
     "Jeans claro bem desbotado, botões metálicos e bolsos no peito."),
    ("b013", "sobe-a-barra", "Jaqueta jeans lavagem média", "jaqueta", "G", 95, None, "bom", "casual", "unissex",
     "Lavagem média, modelagem um pouco larga para usar por cima de moletom."),
    ("b064", "sobe-a-barra", "Calça jeans reta vintage", "calca", "42", 89, None, "bom", "vintage", "unissex",
     "Jeans reto de algodão grosso, cintura alta e barra para ajustar. Escolha a lavagem."),
    ("b002", "sobe-a-barra", "Calça jeans cinza", "calca", "38", 65, None, "otimo", "casual", "unissex",
     "Jeans cinza-chumbo de perna reta, sem rasgos."),
    ("a067", "sobe-a-barra", "Jeans azul com barra dobrada", "calca", "38", 69, None, "otimo", "casual", "feminino",
     "Jeans azul de cintura alta, usado com a barra dobrada. Na foto, com camiseta listrada e sandália."),
    ("b129", "sobe-a-barra", "Short de linho cinza", "shorts", "P", 39, None, "otimo", "casual", "feminino",
     "Linho cinza com cordão na cintura, fresquinho para o verão."),
    ("b030", "sobe-a-barra", "Camiseta estampada branca", "camiseta", "M", 35, None, "otimo", "casual", "feminino",
     "Branca com estampa preta de letreiro, modelagem solta."),
    ("b050", "sobe-a-barra", "Camiseta branca básica", "camiseta", "G", 25, None, "otimo", "minimalista", "unissex",
     "Algodão branco, gola redonda. A base de qualquer look com jeans."),
    ("b116", "sobe-a-barra", "Camiseta azul mescla", "camiseta", "P", 25, None, "otimo", "minimalista", "unissex",
     "Malha azul mescla levinha, manga curta."),
]


def q(v):
    if v is None:
        return "null"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def main():
    refs = [p[0] for p in P] + [b["capa"] for b in BRECHOS]
    assert len(set(refs)) == len(refs), "foto repetida"
    # não repetir fotos da carga 4
    import importlib.util
    spec = importlib.util.spec_from_file_location("c4", ROOT / "scripts" / "gerar-carga-catalogo.py")
    c4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c4)
    usadas = {p[9] for p in c4.P} | {b["capa"] for b in c4.BRECHOS}
    assert not (usadas & {pid(r) for r in refs}), "foto já usada na carga 4"
    assert all(len(p[2]) <= 90 for p in P)

    L = []
    w = L.append
    w("-- ============================================================")
    w("-- REPETECO — carga 6: 5 brechós de DEMONSTRAÇÃO + 50 peças (garimpo Y2K, streetwear, grunge, vintage)")
    w("-- Gerado por scripts/gerar-carga-demo.py (não edite à mão). Rode depois da v11.")
    w("-- Pode ser repetido: brechó (mesmo slug) e peça (mesmo título no mesmo brechó) não duplicam.")
    w("-- Não apaga nem altera nenhum dado existente.")
    w("--")
    w("-- Os 5 brechós são FICTÍCIOS (origem 'demonstracao'): a página de cada um avisa que é um")
    w("-- acervo de demonstração e que as peças não estão à venda. Localização no nível do bairro,")
    w("-- sem número de rua. Logos em assets/img/brechos/. Fotos: Unsplash (licença Unsplash).")
    w("-- Para remover só o que esta carga criou: supabase/carga/7_remover_brechos_demo.sql")
    w("-- ============================================================")
    w("")
    for b in BRECHOS:
        w("insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)")
        w(f"select {q(b['nome'])}, {q(b['slug'])}, {q(b['descricao'])}, 'São Paulo', {q(b['bairro'])}, {q(b['endereco'])}, {b['lat']}, {b['lng']}, 'fisica',")
        w(f"       {q(foto(b['capa'], 1600))}, {q(b['logo'])}, 'approved', 'demonstracao', null")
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
    w("  t.titulo||' — foto ilustrativa (Unsplash)', t.tipo, t.tamanho, t.preco, t.preco_original, t.condicao, t.estilo, t.genero, true, 'publicado', now() - (t.ordem * interval '53 minutes')")
    w("from (values")
    rows = []
    for i, (ref, slug, titulo, tipo, tam, preco, orig, cond, estilo, gen, desc) in enumerate(P):
        descricao = f"{desc} {MARCA}"
        assert len(descricao) <= 1200
        rows.append(f"({i},{q(slug)},{q(titulo)},{q(descricao)},{q(pid(ref))},{q(tipo)},{q(tam)},{preco},{orig if orig else 'null'}::numeric,{q(cond)},{q(estilo)},{q(gen)})")
    w(",\n".join(rows))
    w(") as t(ordem, slug, titulo, descricao, pid, tipo, tamanho, preco, preco_original, condicao, estilo, genero)")
    w("join public.brechos b on b.slug = t.slug")
    w("where not exists (select 1 from public.publicacoes p where p.brecho_id = b.id and p.titulo = t.titulo);")
    out = ROOT / "supabase" / "carga" / "6_brechos_demo_garimpo.sql"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")

    slugs = ", ".join(q(b["slug"]) for b in BRECHOS)
    (ROOT / "supabase" / "carga" / "7_remover_brechos_demo.sql").write_text(f"""-- ============================================================
-- REPETECO — remove o que a carga 6 criou (e só isso)
-- Apaga as 50 peças de demonstração (identificadas pela frase no fim da descrição)
-- e os 5 brechós fictícios, se não tiverem outras peças. Não mexe em mais nada.
-- ============================================================
delete from public.publicacoes p
using public.brechos b
where p.brecho_id = b.id and b.slug in ({slugs}) and b.origem = 'demonstracao'
  and p.descricao like '%{MARCA}';

delete from public.brechos b
where b.slug in ({slugs}) and b.origem = 'demonstracao'
  and not exists (select 1 from public.publicacoes p where p.brecho_id = b.id);
""", encoding="utf-8")
    precos = [p[5] for p in P]
    print(f"{out.relative_to(ROOT)}: {len(BRECHOS)} brechós, {len(P)} peças; {sum(1 for x in precos if x < 100)} abaixo de R$ 100; mediana R$ {sorted(precos)[len(precos)//2]}")


if __name__ == "__main__":
    main()
