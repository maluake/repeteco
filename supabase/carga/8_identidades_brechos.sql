-- ============================================================
-- REPETECO — carga 8: logo e capa ilustrativos para brechós sem imagem
-- Gerado por scripts/gerar-identidades.py (não edite à mão).
-- Só preenche o que está VAZIO: capa ou logo já enviados (pelo dono ou
-- pela administração) nunca são substituídos. Pode ser repetido.
-- Os desenhos (assets/img/brechos/ e assets/img/brechos/capas/) são
-- ilustrativos, criados para o Repeteco — não são as marcas oficiais.
-- ============================================================

begin;

update public.brechos b
   set logo_url  = coalesce(nullif(btrim(b.logo_url), ''), v.logo),
       foto_capa = coalesce(nullif(btrim(b.foto_capa), ''), v.capa)
  from (values
    ('brecho-chique', '/assets/img/brechos/brecho-chique.svg', '/assets/img/brechos/capas/brecho-chique.svg'),
    ('brecho-radiola', '/assets/img/brechos/brecho-radiola.svg', '/assets/img/brechos/capas/brecho-radiola.svg'),
    ('brecho-varal-do-beco', '/assets/img/brechos/brecho-varal-do-beco.svg', '/assets/img/brechos/capas/brecho-varal-do-beco.svg'),
    ('brecho-volta-ao-mundo', '/assets/img/brechos/brecho-volta-ao-mundo.svg', '/assets/img/brechos/capas/brecho-volta-ao-mundo.svg'),
    ('capricho-a-toa', '/assets/img/brechos/capricho-a-toa.svg', '/assets/img/brechos/capas/capricho-a-toa.svg'),
    ('dig-for-fashion-augusta', '/assets/img/brechos/dig-for-fashion-augusta.svg', '/assets/img/brechos/capas/dig-for-fashion-augusta.svg'),
    ('dig-for-fashion-tatuape', '/assets/img/brechos/dig-for-fashion-tatuape.svg', '/assets/img/brechos/capas/dig-for-fashion-tatuape.svg'),
    ('frou-frou-vintage', '/assets/img/brechos/frou-frou-vintage.svg', '/assets/img/brechos/capas/frou-frou-vintage.svg'),
    ('fundinho-brecho', '/assets/img/brechos/fundinho-brecho.svg', '/assets/img/brechos/capas/fundinho-brecho.svg'),
    ('gato-bravo', '/assets/img/brechos/gato-bravo.svg', '/assets/img/brechos/capas/gato-bravo.svg'),
    ('gato-preto-brecho', '/assets/img/brechos/gato-preto-brecho.svg', '/assets/img/brechos/capas/gato-preto-brecho.svg'),
    ('i-need-brecho', '/assets/img/brechos/i-need-brecho.svg', '/assets/img/brechos/capas/i-need-brecho.svg'),
    ('memorial-da-moda', '/assets/img/brechos/memorial-da-moda.svg', '/assets/img/brechos/capas/memorial-da-moda.svg'),
    ('minha-avo-tinha', '/assets/img/brechos/minha-avo-tinha.svg', '/assets/img/brechos/capas/minha-avo-tinha.svg'),
    ('peca-rara-brecho-vila-madalena', '/assets/img/brechos/peca-rara-brecho-vila-madalena.svg', '/assets/img/brechos/capas/peca-rara-brecho-vila-madalena.svg'),
    ('spazio-vintage-brecho', '/assets/img/brechos/spazio-vintage-brecho.svg', '/assets/img/brechos/capas/spazio-vintage-brecho.svg'),
    ('vo-judith-brecho-vintage', '/assets/img/brechos/vo-judith-brecho-vintage.svg', '/assets/img/brechos/capas/vo-judith-brecho-vintage.svg')
  ) as v(slug, logo, capa)
 where b.slug = v.slug
   and (nullif(btrim(b.logo_url), '') is null or nullif(btrim(b.foto_capa), '') is null);

commit;
