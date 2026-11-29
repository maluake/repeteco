#!/usr/bin/env bash
# Roda as migrations + testes de segurança num Postgres LOCAL descartável.
# Cada parte da v5 é enviada como UMA requisição (psql -c), como faz o
# SQL Editor do Supabase, e a v5 roda duas vezes para provar idempotência.
# Uso: PGHOST=/tmp PGPORT=54329 PGUSER=postgres ./supabase/tests/run.sh
set -euo pipefail
cd "$(dirname "$0")/.."
DB=repeteco_test
run_file() { echo "== $1"; psql -q -v ON_ERROR_STOP=1 -d "$DB" -f "$1"; }
run_as_editor() { echo "== $1 (requisição única)"; psql -q -v ON_ERROR_STOP=1 -d "$DB" -c "$(cat "$1")" >/dev/null; }

# Cenário 1: banco criado pela migration v4 (brecho_id text).
# Cenário 2: curtidas/salvos já existiam com brecho_id uuid.
# Cenário 3: tabelas feitas à mão (id sem padrão, regra antiga de role).
for cenario in v4 legado-uuid legado-manual; do
  echo; echo "### Cenário: $cenario"
  psql -q -d postgres -c "drop database if exists $DB" -c "create database $DB"
  run_file tests/00_supabase_stub.sql
  [ "$cenario" = "legado-uuid" ] && run_file tests/05_legado_uuid.sql
  [ "$cenario" = "legado-manual" ] && run_file tests/06_legado_manual.sql
  run_as_editor 01_base_v4.sql
  for round in 1 2; do
    for f in v5/*.sql v6/*.sql v7/*.sql v8/*.sql v9/*.sql v10/*.sql v11/*.sql; do run_as_editor "$f"; done
  done
  run_file tests/10_rls_test.sql
  run_file tests/20_v6_test.sql
  run_file tests/30_v7_test.sql
  run_file tests/40_v8_test.sql
  run_file tests/50_v9_test.sql
  run_file tests/70_v11_test.sql
  # carga: roda duas vezes (não pode duplicar) e depois remove a demonstração
  for round in 1 2; do run_as_editor carga/1_brechos_reais.sql; run_as_editor carga/2_acervo_demonstracao.sql; done
  run_file tests/60_carga_test.sql
  run_as_editor carga/3_remover_demonstracao.sql
  psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) from public.brechos where origem = 'demonstracao'" | grep -q '^ *0$' && echo "== remoção da demonstração ok"
  # o diagnóstico é só leitura e precisa rodar sem erro
  psql -q -v ON_ERROR_STOP=1 -d "$DB" -c "$(cat diagnostico.sql)" >/dev/null && echo "== diagnostico.sql ok"
done

# Cenário 4: banco novo montado pela pasta migrations/ (como faz o
# Supabase CLI em `supabase db reset` / `db push`), seguido dos mesmos testes.
echo; echo "### Cenário: supabase-cli (migrations/)"
psql -q -d postgres -c "drop database if exists $DB" -c "create database $DB"
run_file tests/00_supabase_stub.sql
for f in migrations/*.sql; do run_as_editor "$f"; done
for t in tests/[1-57]*_test.sql; do run_file "$t"; done  # 60 depende da carga
echo "== migrations/ ok"

# Carga 4 (catálogo): roda duas vezes sem duplicar e a remoção só tira o que ela criou.
psql -q -d "$DB" -c "insert into public.brechos (nome, slug, status, origem) values ('Capricho à Toa','capricho-a-toa','approved','cadastro'), ('B.Luxo Vintage','b-luxo-vintage','approved','cadastro'), ('Minha Avó Tinha','minha-avo-tinha','approved','cadastro')"
psql -q -d "$DB" -c "insert into public.publicacoes (brecho_id, titulo, imagem_url, status) select id, 'Peça real', 'https://x.supabase.co/a.webp', 'publicado' from public.brechos where slug = 'capricho-a-toa'"
for round in 1 2; do run_as_editor carga/4_catalogo_brechos_y2k.sql; done
psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) from public.feed_publicacoes where descricao like '%Foto ilustrativa (Unsplash), não do estoque real.'" | grep -q '^ *32$' && echo "== carga 4: 32 peças, sem duplicar"
psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) from public.brechos_publicos where slug in ('fugaz-vintage','brecho-vertical','enjoei-frei-caneca') and latitude is not null" | grep -q '^ *3$' && echo "== carga 4: 3 brechós públicos no mapa"
# Carga 6 (brechós de demonstração): roda duas vezes sem duplicar.
for round in 1 2; do run_as_editor carga/6_brechos_demo_garimpo.sql; done
psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) from public.feed_publicacoes where descricao like '%Peça de demonstração — foto ilustrativa (Unsplash).'" | grep -q '^ *50$' && echo "== carga 6: 50 peças, sem duplicar"
psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) from public.brechos_publicos where origem = 'demonstracao' and latitude is not null" | grep -q '^ *5$' && echo "== carga 6: 5 brechós de demonstração no mapa"
run_as_editor carga/7_remover_brechos_demo.sql
psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) from public.publicacoes where descricao like '%Peça de demonstração%'" | grep -q '^ *0$' && echo "== remoção da carga 6 ok"
run_as_editor carga/5_remover_catalogo.sql
psql -q -v ON_ERROR_STOP=1 -d "$DB" -tc "select count(*) filter (where titulo = 'Peça real') || '/' || count(*) filter (where descricao like '%Foto ilustrativa (Unsplash), não do estoque real.') from public.publicacoes" | grep -q '^ *1/0$' && echo "== remoção da carga 4 preserva a peça real"
