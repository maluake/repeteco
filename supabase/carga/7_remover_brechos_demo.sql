-- ============================================================
-- REPETECO — remove o que a carga 6 criou (e só isso)
-- Apaga as 50 peças de demonstração (identificadas pela frase no fim da descrição)
-- e os 5 brechós fictícios, se não tiverem outras peças. Não mexe em mais nada.
-- ============================================================
delete from public.publicacoes p
using public.brechos b
where p.brecho_id = b.id and b.slug in ('arara-baixa', 'cabide-torto', 'bau-milenio', 'garimpo-lado-b', 'sobe-a-barra') and b.origem = 'demonstracao'
  and p.descricao like '%Peça de demonstração — foto ilustrativa (Unsplash).';

delete from public.brechos b
where b.slug in ('arara-baixa', 'cabide-torto', 'bau-milenio', 'garimpo-lado-b', 'sobe-a-barra') and b.origem = 'demonstracao'
  and not exists (select 1 from public.publicacoes p where p.brecho_id = b.id);
