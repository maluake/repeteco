-- ============================================================
-- REPETECO — remove os 2 brechós de demonstração da carga 9 (e só isso)
-- Apaga as peças de demonstração deles (frase no fim da descrição) e os brechós,
-- se não tiverem outras peças. As capas com foto dos outros 17 brechós ficam.
-- ============================================================
delete from public.publicacoes p
using public.brechos b
where p.brecho_id = b.id and b.slug in ('penduricalho', 'clique-antigo') and b.origem = 'demonstracao'
  and p.descricao like '%Peça de demonstração — foto ilustrativa (Unsplash).';

delete from public.brechos b
where b.slug in ('penduricalho', 'clique-antigo') and b.origem = 'demonstracao'
  and not exists (select 1 from public.publicacoes p where p.brecho_id = b.id);
