-- ============================================================
-- REPETECO — remove o que a carga 4 criou (e só isso)
-- Apaga as peças ilustrativas (identificadas pela frase no fim da descrição)
-- e os três brechós da curadoria criados pela carga 4, se não tiverem
-- outras peças. Não mexe em nenhum outro brechó, peça ou conta.
-- ============================================================
delete from public.publicacoes
where descricao like '%Foto ilustrativa (Unsplash), não do estoque real.';

delete from public.brechos b
where b.slug in ('fugaz-vintage', 'brecho-vertical', 'enjoei-frei-caneca')
  and b.origem = 'curadoria'
  and not exists (select 1 from public.publicacoes p where p.brecho_id = b.id);
