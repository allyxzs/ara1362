# ARA 1362 — Arquivo de Culinária Regional

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1362 logo">

> Fichas de receitas antigas, preservadas com metadados honestos.

Preserva registros e metadados de culinária regional: valida cada registro, pontua a completude dos metadados, detecta ids duplicados e resume o arquivo por década e região.

## O que faz

- Núcleo real e testável — nada de placeholder
- Interface web trilíngue (EN/PT/ES) com seletor e preferência salva; inglês ao abrir
- API JSON local e CLI com demo determinística offline
- Gráfico SVG determinístico gerado pelo próprio programa

## Demo (saída real)

```text
ARA 1362 Regional Culinary Archive — demo (fixed fictional data, reference 2026-12-17)
Archive: 6 records · average completeness 93.8% · duplicates: RC-005
- RC-001 Tacacá dockside card (North, 1974) 100.0% complete
- RC-003 Barreado clay-pot note (South, 1968) 100.0% complete
- RC-005 Moqueca capixaba card (Southeast, 1979) 100.0% complete
- RC-005 Moqueca duplicate scan (Southeast, 1979) 100.0% complete
- RC-002 Acarajé vendor ledger (Northeast, 1963) 87.5% missing notes
- RC-004 Pequi harvest diary (Central-West, 1985) 75.0% missing preservation, notes
By decade: 1960s x2, 1970s x3, 1980s x1
```

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Como rodar

```sh
make check
./bin/ara1362 demo
./bin/ara1362 archive exemplo/registros.json
./bin/ara1362 serve   # http://127.0.0.1:13620
```

Depois abra o endereço local impresso pelo `serve`. Comandos: `demo`, `archive <arquivo.json>`, `grafico`, `serve`, `--version`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1362","porta":13620}`
- `GET /api/demo`
- `POST /api/archive` with the same JSON shape as `exemplo/registros.json`

## Testes

```sh
make check
```

## Privacidade

Roda só em `127.0.0.1`, só biblioteca padrão, zero dependências, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Pontuações e resumos são heurísticas simples sobre os dados que você fornece; não substituem profissional, órgão oficial nem fontes primárias. Os dados da demo são fictícios e fixos.

## Licença

MIT © 2026 allyxzs
