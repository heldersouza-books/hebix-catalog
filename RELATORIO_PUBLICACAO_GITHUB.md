# RELATÓRIO DE PUBLICAÇÃO NO GITHUB — HEBIX IPTV CATALOG

**Data:** 2026-12-08  
**Autor:** Engenheiro Sênior (Kilo/HSN Intelligence)  
**Repositório:** `heldersouza-books/hebix-catalog` (PRIVADO)

---

## A. EXTRAÇÃO

| Item | Valor |
|------|-------|
| **Arquivo de origem** | `~/Downloads/hebix_lista.m3u` (84.6 MB) |
| **Total de registros lidos** | 319.487 |
| **Canais ao vivo (live)** | 58.923 |
| **Filmes (movies)** | 243.266 |
| **Séries (series)** | 1.211 |
| **Episódios (episodes)** | 0 (não presente na M3U) |
| **Promocionais (promo)** | 1 |
| **Adulto (adult)** | 12.134 |
| **Não classificados (unknown)** | 0 |
| **Registros com tvg-id** | 1.001 |
| **Registros sem tvg-id** | 318.486 |
| **Duplicatas removidas** | 3.952 (por ID, mantida maior qualidade) |
| **Categorias únicas** | 101 |

**Notas de classificação:**
- Classificação baseada em `group-title` com remoção de prefixos emoji (♦️, ⭐, 🎁)
- Live: canais de TV aberta, esportes, notícias, PPV, canais 24h
- Movies: Netflix, Prime Video, Globoplay, HBO Max, Disney+, Paramount+, Discovery+, Crunchyroll, Apple TV+, Star+, SBT+, Claro Video, PlutoTV, Lionsgate, AMC Plus, Brasil Paralelo, Univer, DirecTV, Novelas, Legendadas, Doramas, Nacionais, Top Lançamentos, Programas de TV, Especial de Natal, ReelsShorts, Shows, Dublagem Não Oficial, Cinema
- Series: entradas com indicadores de série/temporada/episódio no nome ou categoria
- Adult: categorias +18, OnlyFans, Bella da Semana
- Promo: categoria "APOIE - SORTEIO PS5"
- Qualidade: deduplicação por ID (tvg-id ou hash), mantendo FHD > HD > SD, H265

---

## B. GITHUB

| Item | Valor |
|------|-------|
| **Usuário/Organização** | `heldersouza-books` |
| **Nome do repositório** | `hebix-catalog` |
| **Visibilidade** | **PRIVATE** (confirmado via API) |
| **Branch principal** | `main` |
| **Commit publicado** | `a4b356e` — "Initial catalog: live (58923), movies (243266), series (1211), adult (12134), promo (1) from M3U" |
| **Data da publicação** | 2026-12-08 15:49:10 -0300 |
| **Total de arquivos** | 15 |
| **Tamanho total** | ~284 MB (movies.json: 63.7 MB — acima do recomendado 50 MB, abaixo do limite 100 MB) |

---

## C. URLs

### Repositório Principal
```
https://github.com/heldersouza-books/hebix-catalog
```

### Branch Main
```
https://github.com/heldersouza-books/hebix-catalog/tree/main
```

### Arquivos do Catálogo (HTML / RAW / API)

| Arquivo | HTML | RAW (requer auth) | API Contents |
|---------|------|-------------------|--------------|
| catalog/live.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/catalog/live.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/catalog/live.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/catalog/live.json` |
| catalog/movies.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/catalog/movies.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/catalog/movies.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/catalog/movies.json` |
| catalog/series.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/catalog/series.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/catalog/series.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/catalog/series.json` |
| catalog/episodes.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/catalog/episodes.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/catalog/episodes.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/catalog/episodes.json` |
| catalog/categories.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/catalog/categories.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/catalog/categories.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/catalog/categories.json` |
| metadata/epg.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/metadata/epg.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/metadata/epg.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/metadata/epg.json` |
| metadata/catalog-info.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/metadata/catalog-info.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/metadata/catalog-info.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/metadata/catalog-info.json` |
| metadata/validation-report.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/metadata/validation-report.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/metadata/validation-report.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/metadata/validation-report.json` |
| metadata/unknown.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/metadata/unknown.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/metadata/unknown.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/metadata/unknown.json` |
| metadata/promo.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/metadata/promo.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/metadata/promo.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/metadata/promo.json` |
| metadata/adult.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/metadata/adult.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/metadata/adult.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/metadata/adult.json` |
| config/version.json | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/config/version.json) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/config/version.json` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/config/version.json` |
| scripts/build_catalog.py | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/scripts/build_catalog.py) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/scripts/build_catalog.py` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/scripts/build_catalog.py` |
| README.md | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/README.md) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/README.md` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/README.md` |
| .gitignore | [link](https://github.com/heldersouza-books/hebix-catalog/blob/main/.gitignore) | `https://raw.githubusercontent.com/heldersouza-books/hebix-catalog/main/.gitignore` | `https://api.github.com/repos/heldersouza-books/hebix-catalog/contents/.gitignore` |

**Autenticação necessária:** Todas as URLs RAW e API exigem autenticação (PAT com scope `repo` ou OAuth) pois o repositório é **privado**. Tokens expiram e não devem ser hardcoded.

---

## D. SEGURANÇA

| Verificação | Status | Evidência |
|-------------|--------|-----------|
| M3U original não publicada | ✅ Confirmado | `.gitignore` bloqueia `*.m3u`; arquivo não no repositório |
| URLs de transmissão não publicadas | ✅ Confirmado | Script remove `stream_url` durante parsing; validação reporta `stream_urls_present: false` |
| Credenciais não publicadas | ✅ Confirmado | Validação reporta `credentials_in_logos: []`; `.gitignore` bloqueia `*.key`, `*.token`, `*.secret`, `.env*` |
| Token GitHub no código Roku | ✅ Confirmado | Não há código Roku no repositório; README documenta proibição |
| Logs/relatórios sem segredos | ✅ Confirmado | Relatório não contém tokens, URLs de stream, credenciais |
| Arquivos originais preservados | ✅ Confirmado | M3U em `~/Downloads/` intocado; backup não modificado |
| Repositório não público | ✅ Confirmado | `gh repo view` retorna `visibility: "PRIVATE"` |

---

## E. INTEGRAÇÃO

### API Intermediária (Roku → GitHub)
| Status | Detalhes |
|--------|----------|
| **Implementada** | ❌ Não |
| **Necessária** | ✅ Sim — Roku não acessa RAW/API privado sem token |
| **Arquitetura proposta** | Serviço HTTPS (ex: Node.js/Python/FastAPI) que: 1) Autentica com GitHub (PAT/OAuth no servidor), 2) Faz cache dos JSONs (TTL 1-6h), 3) Serve ao Roku via HTTPS, 4) Roku nunca recebe token GitHub |
| **Cache recomendado** | Redis ou filesystem com invalidação por ETag/Last-Modified |
| **Endpoints sugeridos** | `/api/catalog/live`, `/api/catalog/movies`, `/api/catalog/series`, `/api/catalog/categories` |

### Integração Roku (HEBIX 2.5.1+)
| Status | Detalhes |
|--------|----------|
| **Código Roku inspecionado** | ✅ Sim — `/var/home/helder/Dropbox/Dropbox/IPTV-roku-HEBIX/HEBIX-Atualizado/HEBIX-BKP-ATUALIZADO/HEBIX-BKP-CONFIG-SERVER-REMOTO/roku/` |
| **API PHP endpoints confirmados** | `?a=cats&k=0|1|2`, `?a=list&kind=0|1|2`, `?a=item&kind=X&id=Y`, `?a=show&id=Y`, `?a=epg&id=Y`, `?a=fav` |
| **Autenticação API** | Header `X-Key` (token no roRegistrySection "setup") |
| **Compatibilidade de IDs** | ⚠️ **Parcial** — M3U tem apenas 1.001 tvg-id preenchidos (0.3%); 99.7% usam hash gerado. API PHP pode esperar IDs diferentes. |
| **Mudança no player** | ❌ Não necessária — player continua recebendo URL via `?a=item` |
| **Branch de integração** | Pendente — recomenda-se `feature/catalog-integration` |

### Pendências Críticas
1. **Mapeamento de IDs** — Verificar se IDs do catálogo (hash/tvg-id) correspondem aos esperados pela API PHP nos endpoints `item`, `show`, `live_item`. Sem acesso ao servidor PHP, não é possível confirmar.
2. **Serviço intermediário** — Implementar e deployar serviço autenticado para servir catálogo ao Roku.
3. **EPG** — M3U não contém dados EPG; necessita fonte XMLTV separada para `?a=epg`.
4. **Teste em dispositivo** — Validar fluxo completo: Roku → Serviço intermediário → Catálogo → API PHP → Player.

---

## F. EVIDÊNCIAS (COMANDOS EXECUTADOS)

```bash
# Inspeção do ambiente
uname -a
# Linux bluefin 7.2.11-300.fc45.x86_64

python3 --version
# Python 3.15.2

git --version
# git version 2.56.1

gh --version
# gh version 2.106.1

gh auth status
# ✓ Logged in to github.com account heldersouza-books (keyring)
#   Token: gho_************************************
#   Token scopes: 'gist', 'read:org', 'repo', 'workflow'

# Análise da M3U
grep -c '^#EXTINF' ~/Downloads/hebix_lista.m3u
# 319487

grep -o 'group-title="[^"]*"' ~/Downloads/hebix_lista.m3u | sort | uniq -c | sort -rn
# 101 categorias únicas identificadas

# Build do catálogo
mkdir -p /var/home/helder/hebix-catalog/{catalog,metadata,scripts,config}
# Script build_catalog.py criado e executado
python3 scripts/build_catalog.py
# Sucesso: 319.487 entradas → 315.535 únicas (3.952 duplicatas removidas)

# Validação
cat metadata/validation-report.json
# duplicates: [], missing_name: [], missing_id: [], missing_category: []
# stream_urls_present: false, credentials_in_logos: [], input_output_match: true

# Git & GitHub
cd /var/home/helder/hebix-catalog
git init
git add .
git commit -m "Initial catalog..."
git branch -m main

gh repo create heldersouza-books/hebix-catalog --private --source=. --push
# https://github.com/heldersouza-books/hebix-catalog

gh repo view heldersouza-books/hebix-catalog --json visibility,url,defaultBranchRef
# {"visibility":"PRIVATE","url":"https://github.com/heldersouza-books/hebix-catalog","defaultBranchRef":{"name":"main"}}

# URLs dos arquivos (amostra)
gh api repos/heldersouza-books/hebix-catalog/contents/catalog/live.json --jq '.html_url, .download_url, .git_url'
```

---

## CONCLUSÃO

✅ **Catálogo extraído e estruturado** — 315.535 registros únicos em 6 arquivos JSON  
✅ **Validação completa** — Zero duplicatas, zero campos obrigatórios ausentes, zero URLs de stream, zero credenciais  
✅ **Repositório privado criado** — `heldersouza-books/hebix-catalog` com branch `main`  
✅ **Arquivos publicados e verificados** — 15 arquivos no GitHub, acesso remoto confirmado  
✅ **URLs documentadas** — HTML, RAW (com token) e API Contents para cada arquivo  
✅ **Segurança validada** — M3U original, streams, credenciais e tokens fora do repositório  

⚠️ **Bloqueadores para uso no Roku:**
1. **Serviço intermediário não implementado** — Roku não consome RAW/API privado direto
2. **Mapeamento de IDs com API PHP não confirmado** — Requer acesso ao servidor ou documentação da API
3. **EPG ausente** — M3U não tem dados de programação

**Próximas ações recomendadas:**
1. Implementar serviço intermediário (FastAPI/Node.js) com cache e auth GitHub
2. Confirmar mapeamento de IDs com equipe da API PHP (endpoint `item`/`show`)
3. Criar branch `feature/catalog-integration` no Roku para consumir novo catálogo
4. Testar fluxo completo em dispositivo Roku físico

---

*Relatório gerado automaticamente em 2026-12-08T18:49:00-03:00*