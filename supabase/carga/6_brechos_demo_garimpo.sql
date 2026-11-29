-- ============================================================
-- REPETECO — carga 6: 5 brechós de DEMONSTRAÇÃO + 50 peças (garimpo Y2K, streetwear, grunge, vintage)
-- Gerado por scripts/gerar-carga-demo.py (não edite à mão). Rode depois da v11.
-- Pode ser repetido: brechó (mesmo slug) e peça (mesmo título no mesmo brechó) não duplicam.
-- Não apaga nem altera nenhum dado existente.
--
-- Os 5 brechós são FICTÍCIOS (origem 'demonstracao'): a página de cada um avisa que é um
-- acervo de demonstração e que as peças não estão à venda. Localização no nível do bairro,
-- sem número de rua. Logos em assets/img/brechos/. Fotos: Unsplash (licença Unsplash).
-- Para remover só o que esta carga criou: supabase/carga/7_remover_brechos_demo.sql
-- ============================================================

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Arara Baixa', 'arara-baixa', 'Garimpo de streetwear com preço de feira no Bom Retiro: moletons, calças de moletom, bonés, corta-ventos e tênis, quase tudo abaixo de R$ 100. Arara baixa, preço baixo. Perfil de demonstração do Repeteco.', 'São Paulo', 'Bom Retiro', 'Região da Rua José Paulino (endereço de demonstração)', -23.5339579, -46.6372165, 'fisica',
       'https://images.unsplash.com/photo-1532453288672-3a27e9be9efd?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/arara-baixa.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'arara-baixa');
update public.brechos set horarios = '[null, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "15:00"}]'::jsonb where slug = 'arara-baixa' and horarios is null;

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Cabide Torto', 'cabide-torto', 'Brechó alternativo na Barra Funda: flanela xadrez, couro gasto, coturno, camiseta de banda e tudo o que o grunge e o indie sleaze pedem. Nada aqui fica reto no cabide. Perfil de demonstração do Repeteco.', 'São Paulo', 'Barra Funda', 'Região da Rua Barra Funda (endereço de demonstração)', -23.5280912, -46.6613881, 'fisica',
       'https://images.unsplash.com/photo-1561365452-adb940139ffa?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/cabide-torto.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'cabide-torto');
update public.brechos set horarios = '[null, {"abre": "12:00", "fecha": "20:00"}, {"abre": "12:00", "fecha": "20:00"}, {"abre": "12:00", "fecha": "20:00"}, {"abre": "12:00", "fecha": "20:00"}, {"abre": "12:00", "fecha": "20:00"}, {"abre": "12:00", "fecha": "20:00"}]'::jsonb where slug = 'cabide-torto' and horarios is null;

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Baú Milênio', 'bau-milenio', 'Cápsula do tempo dos anos 2000 na Liberdade: croppeds, saias de tênis, moletons estampados, animal print e tênis coloridos. Curadoria Y2K para montar o look do Pinterest gastando pouco. Perfil de demonstração do Repeteco.', 'São Paulo', 'Liberdade', 'Região da Rua Galvão Bueno (endereço de demonstração)', -23.560958, -46.63485, 'fisica',
       'https://images.unsplash.com/photo-1551232864-3f0890e580d9?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/bau-milenio.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'bau-milenio');
update public.brechos set horarios = '[null, {"abre": "11:00", "fecha": "19:00"}, {"abre": "11:00", "fecha": "19:00"}, {"abre": "11:00", "fecha": "19:00"}, {"abre": "11:00", "fecha": "19:00"}, {"abre": "11:00", "fecha": "19:00"}, {"abre": "11:00", "fecha": "19:00"}]'::jsonb where slug = 'bau-milenio' and horarios is null;

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Garimpo Lado B', 'garimpo-lado-b', 'O lado B do guarda-roupa: tricôs da vovó, vestidos de poá, camurça setentinha, listras e bolsas de couro em Pinheiros. Vintage de verdade, com preço de garimpo. Perfil de demonstração do Repeteco.', 'São Paulo', 'Pinheiros', 'Região da Rua Teodoro Sampaio (endereço de demonstração)', -23.5672121, -46.6936385, 'fisica',
       'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/garimpo-lado-b.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'garimpo-lado-b');
update public.brechos set horarios = '[null, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}]'::jsonb where slug = 'garimpo-lado-b' and horarios is null;

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Sobe a Barra', 'sobe-a-barra', 'Especialista em jeans em Santa Cecília: retas, largas, desbotadas, bermudas e jaquetas, com ajuste de barra na hora. E básicos de algodão para combinar. Perfil de demonstração do Repeteco.', 'São Paulo', 'Santa Cecília', 'Região da Rua Sebastião Pereira (endereço de demonstração)', -23.5397124, -46.6488338, 'fisica',
       'https://images.unsplash.com/photo-1565084888279-aca607ecce0c?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/sobe-a-barra.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'sobe-a-barra');
update public.brechos set horarios = '[null, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "16:00"}]'::jsonb where slug = 'sobe-a-barra' and horarios is null;

-- Categorias: jsonb nas migrações do projeto, text[] em bancos montados de outro jeito.
do $cat$
declare
  v_tipo text := (select data_type from information_schema.columns where table_schema = 'public' and table_name = 'brechos' and column_name = 'categorias');
  r record;
begin
  for r in select * from (values
    ('arara-baixa', '["brechó", "calçados"]'),
    ('cabide-torto', '["brechó", "moda vintage", "calçados"]'),
    ('bau-milenio', '["brechó", "moda vintage"]'),
    ('garimpo-lado-b', '["brechó", "moda vintage"]'),
    ('sobe-a-barra', '["brechó", "moda vintage"]')
  ) as c(slug, cats) loop
    if v_tipo = 'ARRAY' then
      update public.brechos set categorias = array(select jsonb_array_elements_text(r.cats::jsonb)) where slug = r.slug and (categorias is null or cardinality(categorias) = 0);
    else
      execute 'update public.brechos set categorias = $1::jsonb where slug = $2 and (categorias is null or categorias = ''[]''::jsonb)' using r.cats, r.slug;
    end if;
  end loop;
end $cat$;

insert into public.publicacoes (brecho_id, titulo, descricao, imagem_url, thumb_url, imagens, alt_text, tipo, tamanho, preco, preco_original, condicao, estilo, genero, disponivel, status, created_at)
select b.id, t.titulo, t.descricao, 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=1400&q=80', 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=480&q=80',
  jsonb_build_array(jsonb_build_object('url', 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=1400&q=80', 'thumb_url', 'https://images.unsplash.com/'||t.pid||'?auto=format&fit=crop&w=480&q=80', 'alt', t.titulo||' — foto ilustrativa (Unsplash)', 'path', null, 'thumb_path', null)),
  t.titulo||' — foto ilustrativa (Unsplash)', t.tipo, t.tamanho, t.preco, t.preco_original, t.condicao, t.estilo, t.genero, true, 'publicado', now() - (t.ordem * interval '53 minutes')
from (values
(0,'arara-baixa','Moletom cinza com capuz','Cinza mescla, capuz com cordão e bolso canguru. Felpado por dentro, punhos firmes. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1556821840-3a63f95609a7','blusa','M',69,null::numeric,'bom','streetwear','unissex'),
(1,'arara-baixa','Moletom verde-oliva com capuz','Verde-oliva com cordão grosso e modelagem larga. Vai bem com calça preta e boné. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1572495641004-28421ae52e52','blusa','G',79,null::numeric,'otimo','streetwear','unissex'),
(2,'arara-baixa','Calça de moletom cinza','Moletom cinza com elástico na cintura e na barra, caimento folgado. Pede um tênis de cano alto. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1588117305388-c2631a279f82','calca','M',59,null::numeric,'bom','streetwear','unissex'),
(3,'arara-baixa','Calça de moletom azul','Azul acinzentado, cintura alta com elástico e bolsos laterais. Macia e quase sem uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1506629082955-511b1aa562c8','calca','P',45,null::numeric,'otimo','casual','feminino'),
(4,'arara-baixa','Corta-vento colorido anos 90','Corta-vento leve com recortes em preto, amarelo e azul. Zíper funcionando, leve desbotado. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1523398002811-999ca8dec234','jaqueta','G',119,null::numeric,'bom','streetwear','unissex'),
(5,'arara-baixa','Bucket hat bege','Bucket de sarja bege, aba macia. Combina com moletom preto e jeans largo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1578681994506-b8f463449011','chapeu','Único',35,null::numeric,'otimo','streetwear','unissex'),
(6,'arara-baixa','Boné cinza lavado','Boné de algodão com lavagem estonada e regulagem atrás. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1521369909029-2afed882baee','chapeu','Único',25,null::numeric,'bom','streetwear','unissex'),
(7,'arara-baixa','Tênis de tela cinza','Tênis de malha cinza com sola de borracha e detalhe neon. Pouco uso, solado inteiro. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1562183241-b937e95585b6','tenis','41',129,160::numeric,'bom','esportivo','unissex'),
(8,'arara-baixa','Camiseta verde-musgo básica','Algodão grosso verde-musgo, gola redonda reforçada. Básica que vai com tudo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1523381210434-271e8be1f52b','camiseta','M',29,null::numeric,'otimo','casual','unissex'),
(9,'arara-baixa','Jaqueta utilitária verde','Sarja verde-militar com bolsos grandes na frente. Por cima de moletom fica perfeita. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1544022613-e87ca75a784a','jaqueta','M',99,null::numeric,'bom','workwear','unissex'),
(10,'cabide-torto','Camisa xadrez de flanela','Flanela xadrez preto e cinza, bolsos no peito. Usada aberta por cima de camiseta, puro anos 90. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1611312449412-6cefac5dc3e4','camisa','G',59,null::numeric,'bom','grunge','unissex'),
(11,'cabide-torto','Jaqueta de couro preta biker','Couro preto com zíper diagonal e gola de lapela. Couro amaciado pelo uso, forro inteiro. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1521223890158-f9f7c3d5d504','jaqueta','M',189,240::numeric,'bom','grunge','unissex'),
(12,'cabide-torto','Camiseta vermelha gráfica','Vermelha com letreiro em preto e dourado. Fica ótima com jaqueta oversized e óculos redondo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1529139574466-a303027c1d8b','camiseta','M',45,null::numeric,'bom','grunge','unissex'),
(13,'cabide-torto','Camiseta com estampa nas costas','Branca com desenho de traço fino nas costas. Algodão macio, levemente amarelado na gola. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1564859228273-274232fdb516','camiseta','G',39,null::numeric,'bom','streetwear','masculino'),
(14,'cabide-torto','Jaqueta aviador com pelúcia','Couro sintético preto com gola e punhos de pelúcia. Volumosa e quentinha. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1532332248682-206cc786359f','jaqueta','G',159,null::numeric,'bom','grunge','masculino'),
(15,'cabide-torto','Anoraque verde-musgo','Tecido impermeável verde-musgo, capuz e bolsos com lapela. Para os dias de garoa. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1548883354-94bcfe321cbb','jaqueta','G',89,null::numeric,'bom','workwear','masculino'),
(16,'cabide-torto','Bota de couro marrom com cadarço','Bota de cano curto em couro marrom, cadarço e solado tratorado. Marcas de uso no bico. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1479064555552-3ef4979f8908','bota','40',139,null::numeric,'bom','grunge','unissex'),
(17,'cabide-torto','Calça jeans reta lavagem escura','Jeans escuro de perna reta, cintura média. Desbotado natural nos bolsos. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1567113463300-102a7eb3cb26','calca','40',69,null::numeric,'bom','grunge','unissex'),
(18,'cabide-torto','Jaqueta bomber laranja','Bomber de nylon laranja-queimado, punhos canelados e bolso na manga. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1591047139829-d91aecb6caea','jaqueta','M',89,null::numeric,'otimo','anos-90','unissex'),
(19,'cabide-torto','Colar de correntes douradas','Duas correntes finas douradas, uma com pingente. Para usar sobrepostas. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1590548784585-643d2b9f2925','bijuteria','Único',25,null::numeric,'otimo','grunge','feminino'),
(20,'bau-milenio','Moletom vermelho estampado','Vermelho com estampa branca no peito, modelagem larga. Usado como vestidinho com bota. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1485230895905-ec40ba36b9bc','blusa','M',69,null::numeric,'otimo','y2k','feminino'),
(21,'bau-milenio','Cropped de tricô cinza','Tricô canelado cinza, gola alta e comprimento cropped. Com jeans de cintura baixa, é Y2K puro. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1534126416832-a88fdf2911c2','blusa','P',49,null::numeric,'otimo','y2k','feminino'),
(22,'bau-milenio','Saia de tênis plissada branca','Mini saia plissada branca com short por baixo. Combina com jaqueta jeans e meia branca. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1582142306909-195724d33ffc','saia','P',45,null::numeric,'otimo','y2k','feminino'),
(23,'bau-milenio','Camisa bordada cropped','Camisa branca com florzinhas bordadas, usada amarrada na cintura. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1564257631407-4deb1f99d992','camisa','M',55,null::numeric,'otimo','romantico','feminino'),
(24,'bau-milenio','Blusa ombro a ombro listrada','Listras pretas e brancas, decote ombro a ombro com babado. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1503185912284-5271ff81b9a8','blusa','P',39,null::numeric,'bom','y2k','feminino'),
(25,'bau-milenio','Camisa de botão animal print','Estampa de onça em tons de marrom, manga curta e tecido fluido. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1536766820879-059fec98ec0a','camisa','G',59,null::numeric,'bom','y2k','unissex'),
(26,'bau-milenio','Moletom rosa claro','Moletom gola careca rosa-bebê. Com jeans rasgado e tênis branco. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1516826957135-700dedea698c','blusa','M',59,null::numeric,'bom','y2k','unissex'),
(27,'bau-milenio','Tênis rosa e lilás anos 2000','Tênis com câmara de ar, recortes em rosa-chiclete, lilás e azul. Quase sem uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1511556532299-8f662fc26c06','tenis','37',149,190::numeric,'otimo','y2k','feminino'),
(28,'bau-milenio','Carteira caramelo de couro','Carteira de couro caramelo com fecho de pressão e divisórias. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1537832816519-689ad163238b','acessorio','Único',35,null::numeric,'bom','vintage','unissex'),
(29,'bau-milenio','Blusa de renda off-white','Renda delicada off-white, manga longa. Por baixo de colete ou sozinha com top. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1509319117193-57bab727e09d','blusa','M',45,null::numeric,'otimo','romantico','feminino'),
(30,'garimpo-lado-b','Vestido de poá vermelho','Vermelho com bolinhas brancas, manga bufante e fenda lateral. Leve e com movimento. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1502716119720-b23a93e5fe1b','vestido','M',89,null::numeric,'otimo','vintage','feminino'),
(31,'garimpo-lado-b','Suéter chevron caramelo','Tricô com desenho em chevron caramelo e off-white. Setentinha, combina com bota. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1475180098004-ca77a66827be','tricot','M',79,null::numeric,'bom','anos-70','feminino'),
(32,'garimpo-lado-b','Cardigã off-white de tricô','Cardigã de tricô grosso off-white, bolsos e botões de madeira. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1516762689617-e1cffcef479d','tricot','M',65,null::numeric,'otimo','vintage','feminino'),
(33,'garimpo-lado-b','Suéter de tricô creme','Tricô trançado creme, gola careca e punhos canelados. Daqueles que duram décadas. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1624623278313-a930126a11c3','tricot','G',59,null::numeric,'otimo','vintage','unissex'),
(34,'garimpo-lado-b','Jaqueta de camurça caramelo','Camurça caramelo com corte reto e botões de pressão. Pequenas marcas de uso nas mangas. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1495121605193-b116b5b9c5fe','jaqueta','M',149,null::numeric,'bom','anos-70','unissex'),
(35,'garimpo-lado-b','Chemise listrada azul','Vestido chemise em listras azuis e brancas, com cinto do mesmo tecido. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1589810635657-232948472d98','vestido','M',69,null::numeric,'otimo','casual','feminino'),
(36,'garimpo-lado-b','Camiseta listrada marinho','Listras marinho e branco, malha leve. Clássico francês de arara. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1596609548086-85bbf8ddb6b9','camiseta','M',35,null::numeric,'otimo','casual','unissex'),
(37,'garimpo-lado-b','Moletom laranja gola careca','Laranja vibrante, felpado e de modelagem reta. Com jeans claro fica lindo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1578587018452-892bacefd3f2','blusa','M',55,null::numeric,'bom','anos-90','unissex'),
(38,'garimpo-lado-b','Bolsa de couro verde-petróleo','Bolsa estruturada verde-petróleo com fecho dourado e alça de mão. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1594223274512-ad4803739b7c','bolsa','Único',119,null::numeric,'otimo','vintage','feminino'),
(39,'garimpo-lado-b','Regatas de alcinha (kit com 3)','Três regatas de alcinha em preto, cinza e branco. Valor pelo kit. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1525171254930-643fc658b64e','blusa','P',39,null::numeric,'otimo','minimalista','feminino'),
(40,'sobe-a-barra','Bermuda jeans desfiada','Bermuda jeans lavagem média com barra desfiada. Escolha o tom na arara. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1576995853123-5a10305d93c0','shorts','40',49,null::numeric,'bom','streetwear','unissex'),
(41,'sobe-a-barra','Jaqueta jeans desbotada','Jeans claro bem desbotado, botões metálicos e bolsos no peito. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1543076447-215ad9ba6923','jaqueta','M',89,null::numeric,'bom','anos-90','unissex'),
(42,'sobe-a-barra','Jaqueta jeans lavagem média','Lavagem média, modelagem um pouco larga para usar por cima de moletom. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1517841905240-472988babdf9','jaqueta','G',95,null::numeric,'bom','casual','unissex'),
(43,'sobe-a-barra','Calça jeans reta vintage','Jeans reto de algodão grosso, cintura alta e barra para ajustar. Escolha a lavagem. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1605518216938-7c31b7b14ad0','calca','42',89,null::numeric,'bom','vintage','unissex'),
(44,'sobe-a-barra','Calça jeans cinza','Jeans cinza-chumbo de perna reta, sem rasgos. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1467043237213-65f2da53396f','calca','38',65,null::numeric,'otimo','casual','unissex'),
(45,'sobe-a-barra','Jeans azul com barra dobrada','Jeans azul de cintura alta, usado com a barra dobrada. Na foto, com camiseta listrada e sandália. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1525507119028-ed4c629a60a3','calca','38',69,null::numeric,'otimo','casual','feminino'),
(46,'sobe-a-barra','Short de linho cinza','Linho cinza com cordão na cintura, fresquinho para o verão. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1598522325074-042db73aa4e6','shorts','P',39,null::numeric,'otimo','casual','feminino'),
(47,'sobe-a-barra','Camiseta estampada branca','Branca com estampa preta de letreiro, modelagem solta. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1554568218-0f1715e72254','camiseta','M',35,null::numeric,'otimo','casual','feminino'),
(48,'sobe-a-barra','Camiseta branca básica','Algodão branco, gola redonda. A base de qualquer look com jeans. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1581655353564-df123a1eb820','camiseta','G',25,null::numeric,'otimo','minimalista','unissex'),
(49,'sobe-a-barra','Camiseta azul mescla','Malha azul mescla levinha, manga curta. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1564584217132-2271feaeb3c5','camiseta','P',25,null::numeric,'otimo','minimalista','unissex')
) as t(ordem, slug, titulo, descricao, pid, tipo, tamanho, preco, preco_original, condicao, estilo, genero)
join public.brechos b on b.slug = t.slug
where not exists (select 1 from public.publicacoes p where p.brecho_id = b.id and p.titulo = t.titulo);
