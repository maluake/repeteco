-- ============================================================
-- REPETECO — carga 9: banners com foto + 2 brechós de DEMONSTRAÇÃO de acessórios e câmeras
-- Gerado por scripts/gerar-carga-acessorios.py (não edite à mão). Rode depois da carga 8.
-- Pode ser repetido: nada duplica.
--
-- 1) Troca a capa desenhada (SVG da carga 8) por uma foto do Unsplash nos 17 brechós que a
--    receberam. Só onde a capa AINDA é aquele SVG: capa enviada pelo dono não é tocada.
--    Os logos não mudam.
-- 2) Cria Penduricalho (acessórios) e Clique Antigo (câmeras), FICTÍCIOS (origem 'demonstracao'),
--    com 42 e 11 peças. Fotos ilustrativas do Unsplash (licença Unsplash).
-- Para remover só os 2 brechós e as peças: supabase/carga/10_remover_acessorios.sql
-- ============================================================

update public.brechos b set foto_capa = v.capa
  from (values
    ('brecho-chique', 'https://images.unsplash.com/photo-1612423284934-2850a4ea6b0f?auto=format&fit=crop&w=1600&q=80'),
    ('brecho-radiola', 'https://images.unsplash.com/photo-1558191053-8edcb01e1da3?auto=format&fit=crop&w=1600&q=80'),
    ('brecho-varal-do-beco', 'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=1600&q=80'),
    ('brecho-volta-ao-mundo', 'https://images.unsplash.com/photo-1539109136881-3be0616acf4b?auto=format&fit=crop&w=1600&q=80'),
    ('capricho-a-toa', 'https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1600&q=80'),
    ('dig-for-fashion-augusta', 'https://images.unsplash.com/photo-1521335629791-ce4aec67dd15?auto=format&fit=crop&w=1600&q=80'),
    ('dig-for-fashion-tatuape', 'https://images.unsplash.com/photo-1542060748-10c28b62716f?auto=format&fit=crop&w=1600&q=80'),
    ('frou-frou-vintage', 'https://images.unsplash.com/photo-1555529669-e69e7aa0ba9a?auto=format&fit=crop&w=1600&q=80'),
    ('fundinho-brecho', 'https://images.unsplash.com/photo-1578932750294-f5075e85f44a?auto=format&fit=crop&w=1600&q=80'),
    ('gato-bravo', 'https://images.unsplash.com/photo-1561052967-61fc91e48d79?auto=format&fit=crop&w=1600&q=80'),
    ('gato-preto-brecho', 'https://images.unsplash.com/photo-1533659828870-95ee305cee3e?auto=format&fit=crop&w=1600&q=80'),
    ('i-need-brecho', 'https://images.unsplash.com/photo-1441984904996-e0b6ba687e04?auto=format&fit=crop&w=1600&q=80'),
    ('memorial-da-moda', 'https://images.unsplash.com/photo-1529958030586-3aae4ca485ff?auto=format&fit=crop&w=1600&q=80'),
    ('minha-avo-tinha', 'https://images.unsplash.com/photo-1558769132-cb1aea458c5e?auto=format&fit=crop&w=1600&q=80'),
    ('peca-rara-brecho-vila-madalena', 'https://images.unsplash.com/photo-1601924994987-69e26d50dc26?auto=format&fit=crop&w=1600&q=80'),
    ('spazio-vintage-brecho', 'https://images.unsplash.com/photo-1578632292335-df3abbb0d586?auto=format&fit=crop&w=1600&q=80'),
    ('vo-judith-brecho-vintage', 'https://images.unsplash.com/photo-1505022610485-0249ba5b3675?auto=format&fit=crop&w=1600&q=80')
  ) as v(slug, capa)
 where b.slug = v.slug and b.foto_capa = '/assets/img/brechos/capas/' || v.slug || '.svg';

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Penduricalho', 'penduricalho', 'Brechó de acessórios em Perdizes: óculos de sol de todas as décadas, brincos, colares, anéis, pulseiras e lenços, quase tudo abaixo de R$ 100. O detalhe que fecha o look. Perfil de demonstração do Repeteco.', 'São Paulo', 'Perdizes', 'Região da Rua Cardoso de Almeida (endereço de demonstração)', -23.5367, -46.6776, 'fisica',
       'https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/penduricalho.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'penduricalho');
update public.brechos set horarios = '[null, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "19:00"}, {"abre": "10:00", "fecha": "15:00"}]'::jsonb where slug = 'penduricalho' and horarios is null;

insert into public.brechos (nome, slug, descricao, cidade, bairro, endereco, latitude, longitude, modalidade, foto_capa, logo_url, status, origem, user_id)
select 'Clique Antigo', 'clique-antigo', 'Câmeras usadas e revisadas no centro: analógicas de filme, instantâneas, compactas e digitais, além de lentes. Testamos tudo antes de pôr na vitrine. Perfil de demonstração do Repeteco.', 'São Paulo', 'República', 'Região da Rua Conselheiro Crispiniano (endereço de demonstração)', -23.544, -46.6375, 'fisica',
       'https://images.unsplash.com/photo-1542567455-cd733f23fbb1?auto=format&fit=crop&w=1600&q=80', '/assets/img/brechos/clique-antigo.svg', 'approved', 'demonstracao', null
where not exists (select 1 from public.brechos where slug = 'clique-antigo');
update public.brechos set horarios = '[null, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "18:00"}, {"abre": "09:00", "fecha": "13:00"}]'::jsonb where slug = 'clique-antigo' and horarios is null;

-- Categorias: jsonb nas migrações do projeto, text[] em bancos montados de outro jeito.
do $cat$
declare
  v_tipo text := (select data_type from information_schema.columns where table_schema = 'public' and table_name = 'brechos' and column_name = 'categorias');
  r record;
begin
  for r in select * from (values
    ('penduricalho', '["brechó", "acessórios", "bijuterias"]'),
    ('clique-antigo', '["brechó", "câmeras", "colecionáveis"]')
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
  t.titulo||' — foto ilustrativa (Unsplash)', t.tipo, t.tamanho, t.preco, t.preco_original, t.condicao, t.estilo, t.genero, true, 'publicado', now() - (t.ordem * interval '47 minutes')
from (values
(0,'penduricalho','Óculos de sol quadrado preto','Armação de acetato preto, lentes escuras e hastes firmes. O quadrado clássico que vai com tudo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1572635196237-14b3f281503f','oculos','Único'::text,89,120::numeric,'otimo','vintage','unissex'),
(1,'penduricalho','Óculos de sol clubmaster degradê','Armação clubmaster preta com aro inferior de metal e lente degradê cinza. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1584036553516-bf83210aa16c','oculos','Único'::text,79,null::numeric,'otimo','vintage','unissex'),
(2,'penduricalho','Armação clubmaster tartaruga','Armação de grau estilo clubmaster, acetato tartaruga e metal dourado. Lentes de demonstração, troque pelas suas. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1574258495973-f010dfbb5371','oculos','Único'::text,69,null::numeric,'bom','vintage','unissex'),
(3,'penduricalho','Armação clubmaster preta','Armação de grau preta com aro de metal embaixo. Leve marca de uso nas hastes. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1591076482161-42ce6da69f67','oculos','Único'::text,59,null::numeric,'bom','vintage','unissex'),
(4,'penduricalho','Armação redonda de metal prata','Armação fininha de metal prateado, aro redondo grande. Fica ótima com camisa larga. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1614715838608-dd527c46231d','oculos','Único'::text,55,null::numeric,'otimo','anos-90','unissex'),
(5,'penduricalho','Óculos de sol gatinho nude','Armação gatinho em tom nude com lentes marrons degradê. Delicado e muito anos 2000. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1508296695146-257a814070b4','oculos','Único'::text,75,null::numeric,'otimo','y2k','feminino'),
(6,'penduricalho','Óculos de sol redondo rosé','Armação translúcida rosé com lentes claras. Vem com estojo amarelo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1509695507497-903c140c43b0','oculos','Único'::text,49,null::numeric,'bom','y2k','feminino'),
(7,'penduricalho','Óculos de sol transparente lente âmbar','Armação de acetato cristal e lente âmbar espelhada. Cara de verão setentinha. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1577803645773-f96470509666','oculos','Único'::text,65,null::numeric,'otimo','anos-70','unissex'),
(8,'penduricalho','Óculos de sol retangular lente roxa','Armação preta retangular com lente roxa degradê. Puro Y2K. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1563903530908-afdd155d057a','oculos','Único'::text,45,null::numeric,'bom','y2k','unissex'),
(9,'penduricalho','Óculos de sol arredondado preto','Armação preta arredondada com lentes escuras. Básico para levar na bolsa. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1473496169904-658ba7c44d8a','oculos','Único'::text,49,null::numeric,'bom','vintage','unissex'),
(10,'penduricalho','Óculos de sol redondo lente espelhada','Armação redonda grande com lente espelhada prata. Fotografado no corpo para dar ideia do tamanho. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1469334031218-e382a71b716b','oculos','Único'::text,55,null::numeric,'bom','anos-70','feminino'),
(11,'penduricalho','Óculos de sol clubmaster verde-garrafa','Clubmaster com lente verde escura. Combina com camisa branca e saia de botões. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1583846783214-7229a91b20ed','oculos','Único'::text,69,null::numeric,'otimo','vintage','unissex'),
(12,'penduricalho','Óculos de sol de armação fina','Armação fininha preta com lentes pequenas, bem anos 90. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1581044777550-4cfa60707c03','oculos','Único'::text,39,null::numeric,'bom','anos-90','feminino'),
(13,'penduricalho','Óculos de sol redondo de metal','Aro redondo de metal dourado e lente escura. Fica ótimo com jaqueta de couro. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1487222477894-8943e31ef7b2','oculos','Único'::text,59,null::numeric,'otimo','anos-70','masculino'),
(14,'penduricalho','Brinco longo de strass com pedra azul','Par de brincos longos com strass e pedra azul em gota. Para festa. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1535632066927-ab7c9ab60908','bijuteria','Único'::text,45,null::numeric,'otimo','vintage','feminino'),
(15,'penduricalho','Brinco gota rosé com strass','Par de brincos pendentes com pedra rosé em gota e contorno de strass. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1629224316810-9d8805b95e76','bijuteria','Único'::text,35,null::numeric,'otimo','vintage','feminino'),
(16,'penduricalho','Brinco coração de cristal azul','Par de brincos de gancho dourado com coração de cristal azul. Sem uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1630019852942-f89202989a59','bijuteria','Único'::text,25,null::numeric,'nova','y2k','feminino'),
(17,'penduricalho','Argola dourada torcida','Par de argolas médias douradas com textura de corrente torcida. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1617038220319-276d3cfab638','bijuteria','Único'::text,29,null::numeric,'otimo','anos-90','feminino'),
(18,'penduricalho','Argola pequena prateada','Par de argolinhas prateadas para o dia a dia. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1600721391776-b5cd0e0048f9','bijuteria','Único'::text,19,null::numeric,'bom','casual','feminino'),
(19,'penduricalho','Brinco longo dourado franjado','Par de brincos longos dourados com pingentes em cascata. Fotografado no corpo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1566174053879-31528523f8ae','bijuteria','Único'::text,39,null::numeric,'otimo','vintage','feminino'),
(20,'penduricalho','Conjunto colar e brincos dourados','Gargantilha dourada trabalhada com pedras vinho e o par de brincos combinando. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1601121141461-9d6647bca1ed','bijuteria','Único'::text,89,130::numeric,'otimo','vintage','feminino'),
(21,'penduricalho','Lenço listrado com franja','Lenço de tecido leve listrado em vinho, cinza e azul, com franjas. Vira bandana, faixa de cabelo ou cachecol. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1609803384069-19f3e5a70e75','acessorio','Único'::text,29,null::numeric,'bom','vintage','unissex'),
(22,'penduricalho','Colar de pérolas com estojo','Colar de pérolas de fio único com fecho de strass. Vem no estojo vermelho. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1515562141207-7a88fb7ce338','bijuteria','Único'::text,79,null::numeric,'otimo','vintage','feminino'),
(23,'penduricalho','Colar fino com pérola','Corrente dourada fininha com uma pérola pendente. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1611085583191-a3b181a88401','bijuteria','Único'::text,35,null::numeric,'otimo','minimalista','feminino'),
(24,'penduricalho','Colar coração de strass','Corrente prateada com pingente de coração vazado cravejado. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1588444837495-c6cfeb53f32d','bijuteria','Único'::text,39,null::numeric,'otimo','y2k','feminino'),
(25,'penduricalho','Colar com pingente dourado','Corrente dourada fina com pingente pequeno. Fotografado no corpo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1620656798579-1984d9e87df7','bijuteria','Único'::text,29,null::numeric,'bom','minimalista','feminino'),
(26,'penduricalho','Colar de elos grossos dourado','Corrente de elos grossos dourada, fecho firme. Vai bem com camiseta preta. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1633810542706-90e5ff7557be','bijuteria','Único'::text,49,null::numeric,'otimo','anos-90','feminino'),
(27,'penduricalho','Mix de colares com medalha','Três correntes douradas de tamanhos diferentes, uma com medalha redonda. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1635767798638-3e25273a8236','bijuteria','Único'::text,55,null::numeric,'otimo','boho','feminino'),
(28,'penduricalho','Choker de malha dourada','Gargantilha lisa de malha dourada achatada, bem anos 90. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1616837874254-8d5aaa63e273','bijuteria','Único'::text,39,null::numeric,'otimo','anos-90','feminino'),
(29,'penduricalho','Pulseira de strass','Pulseira prateada de elos ovais cravejados de strass. Brilha muito à noite. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1573408301185-9146fe634ad0','bijuteria','Único'::text,45,null::numeric,'otimo','vintage','feminino'),
(30,'penduricalho','Pulseira rosé com zircônias','Pulseira rígida em tom rosé com zircônias em trama de laços. Sem uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1611591437281-460bfbe1220a','bijuteria','Único'::text,39,null::numeric,'nova','vintage','feminino'),
(31,'penduricalho','Pulseira fina dourada','Pulseira de corrente fininha dourada com fecho de mosquetão. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1596944924616-7b38e7cfac36','bijuteria','Único'::text,19,null::numeric,'bom','minimalista','feminino'),
(32,'penduricalho','Pulseira de elos grossos dourada','Pulseira de corrente grossa dourada. Pesadinha e muito anos 80. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1602173574767-37ac01994b2a','bijuteria','Único'::text,35,null::numeric,'otimo','anos-80','feminino'),
(33,'penduricalho','Kit braceletes dourados','Conjunto de braceletes finos dourados e um bracelete largo vazado. Fotografado no corpo. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1583292650898-7d22cd27ca6f','bijuteria','Único'::text,45,null::numeric,'bom','boho','feminino'),
(34,'penduricalho','Lote de pulseiras e colares dourados','Várias pulseirinhas torcidas e duas correntes douradas, vendidas juntas. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1611107683227-e9060eccd846','bijuteria','Único'::text,59,null::numeric,'bom','vintage','feminino'),
(35,'penduricalho','Lote de bijuterias variadas','Mistura de argolas, correntes, pingentes e broches dourados e prateados. Para garimpar em casa. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1606760227091-3dd870d97f1d','bijuteria','Único'::text,79,null::numeric,'marcas','vintage','feminino'),
(36,'penduricalho','Anel solitário com halo','Anel prateado com pedra central clara, halo rosé e aro cravejado. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1605100804763-247f67b3557e','bijuteria','Único'::text,39,null::numeric,'otimo','vintage','feminino'),
(37,'penduricalho','Trio de anéis com pedras','Três anéis dourados: um com pedra verde-água, um com pedra laranja e um liso. Vendidos juntos. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1608042314453-ae338d80c427','bijuteria','Único'::text,49,null::numeric,'otimo','boho','feminino'),
(38,'penduricalho','Trio de anéis delicados dourados','Três aneizinhos dourados com detalhes cravejados, na caixinha. Sem uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1631982690223-8aa4be0a2497','bijuteria','Único'::text,39,null::numeric,'nova','minimalista','feminino'),
(39,'penduricalho','Anel prateado cruzado','Anel prateado de aro duplo cruzado, um deles cravejado. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1589674781759-c21c37956a44','bijuteria','Único'::text,29,null::numeric,'otimo','y2k','feminino'),
(40,'penduricalho','Anel flor de pedras','Anel grande em forma de flor com pedras roxas e amarelas e contorno de strass. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1602751584552-8ba73aad10e1','bijuteria','Único'::text,55,null::numeric,'otimo','vintage','feminino'),
(41,'penduricalho','Anel com pedra rosa','Anel rosé com pedra retangular rosa cercada de strass. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1603561591411-07134e71a2a9','bijuteria','Único'::text,45,null::numeric,'otimo','vintage','feminino'),
(42,'clique-antigo','Câmera analógica Canon AE-1','Câmera de filme 35 mm Canon AE-1 com lente 50 mm. Corpo prata e preto, fotômetro funcionando. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1491796014055-e6835cdcd4c6','eletronico',null::text,890,1100::numeric,'bom','anos-70','unissex'),
(43,'clique-antigo','Câmera compacta Konica a filme','Compacta 35 mm Konica de telêmetro, lente fixa. Marcas de uso no corpo, mecânica revisada. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1460134846237-51c777df6111','eletronico',null::text,420,null::numeric,'bom','anos-70','unissex'),
(44,'clique-antigo','Câmera bi-objetiva de médio formato','Câmera TLR de médio formato (filme 120), com visor de cima. Peça de colecionador, funcionando. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1495121553079-4c61bcce1894','eletronico',null::text,1200,null::numeric,'bom','vintage','unissex'),
(45,'clique-antigo','Câmera analógica Fujica','Câmera de filme 35 mm Fujica com lente e alça. Corpo com marcas de uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1607462109225-6b64ae2dd3cb','eletronico',null::text,520,null::numeric,'bom','anos-70','unissex'),
(46,'clique-antigo','Câmera instantânea Polaroid OneStep','Polaroid OneStep branca com faixa colorida, usa filme instantâneo. Testada. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1526170375885-4d8ecf77b99f','eletronico',null::text,450,600::numeric,'otimo','anos-80','unissex'),
(47,'clique-antigo','Câmera compacta digital retrô prata','Digital de lente fixa com visual de telêmetro clássico, corpo prata. Acompanha alça. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1510127034890-ba27508e9f1c','eletronico',null::text,2900,null::numeric,'otimo','vintage','unissex'),
(48,'clique-antigo','Câmera mirrorless Fujifilm com lente','Mirrorless Fujifilm de corpo preto com lente zoom. Pouco uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1452780212940-6f5c0d14d848','eletronico',null::text,2400,null::numeric,'otimo','casual','unissex'),
(49,'clique-antigo','Câmera DSLR Canon full frame','DSLR Canon profissional com lente. Contagem de cliques informada na loja. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1495707902641-75cac588d2e9','eletronico',null::text,3200,null::numeric,'bom','casual','unissex'),
(50,'clique-antigo','Câmera DSLR Canon de entrada','DSLR Canon compacta com lente do kit. Boa para quem está começando. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1502920917128-1aa500764cbd','eletronico',null::text,1300,null::numeric,'bom','casual','unissex'),
(51,'clique-antigo','Câmera DSLR Nikon com lente 50 mm','DSLR Nikon de corpo preto com lente fixa 50 mm. Marcas leves de uso. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1564466809058-bf4114d55352','eletronico',null::text,2800,null::numeric,'bom','casual','unissex'),
(52,'clique-antigo','Lente grande-angular com para-sol','Lente zoom grande-angular com para-sol pétala. Vidros sem fungo nem riscos. Peça de demonstração — foto ilustrativa (Unsplash).','photo-1617005082133-548c4dd27f35','eletronico',null::text,1500,null::numeric,'otimo','casual','unissex')
) as t(ordem, slug, titulo, descricao, pid, tipo, tamanho, preco, preco_original, condicao, estilo, genero)
join public.brechos b on b.slug = t.slug
where not exists (select 1 from public.publicacoes p where p.brecho_id = b.id and p.titulo = t.titulo);
