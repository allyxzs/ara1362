# ARA 1362 — Archivo de Cocina Regional

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1362 logo">

> Fichas de recetas antiguas, preservadas con metadatos honestos.

Preserva registros y metadatos de cocina regional: valida cada registro, puntúa la completitud de los metadatos, detecta ids duplicados y resume el archivo por década y región.

## Qué hace

- Núcleo real y comprobable — nada de marcador
- Interfaz web trilingüe (EN/PT/ES) con selector y preferencia guardada; inglés al abrir
- API JSON local y CLI con demo determinista sin conexión
- Gráfico SVG determinista generado por el propio programa

## Demo (salida real)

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

## Cómo ejecutar

```sh
make check
./bin/ara1362 demo
./bin/ara1362 archive exemplo/registros.json
./bin/ara1362 serve   # http://127.0.0.1:13620
```

Luego abre la dirección local impresa por `serve`. Comandos: `demo`, `archive <archivo.json>`, `grafico`, `serve`, `--version`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1362","porta":13620}`
- `GET /api/demo`
- `POST /api/archive` with the same JSON shape as `exemplo/registros.json`

## Pruebas

```sh
make check
```

## Privacidad

Funciona solo en `127.0.0.1`, solo biblioteca estándar, cero dependencias, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de tu máquina.

## Límites honestos

Las puntuaciones y resúmenes son heurísticas simples sobre los datos que aportas; no sustituyen a un profesional, un organismo oficial ni fuentes primarias. Los datos de la demo son ficticios y fijos.

## Licencia

MIT © 2026 allyxzs
