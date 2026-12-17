<p align="center"><img src="assets/demo.gif" alt="ARA 1270 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1270 logo" width="120"></p>

# ARA 1270 — Gestor de Reclutamiento

**El embudo de candidatos etapa por etapa — conversiones, cuello de botella y tiempo hasta contratar, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1270/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1270 organiza procesos e indicadores de reclutamiento: candidatos por etapa se convierten en conversiones por etapa, tasa general de contratación, etapa cuello de botella, pérdida de candidatos y días medios totales por el embudo.

- Candidatos por etapa
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista offline, gráfico SVG del propio código

## Interfaz

![ARA 1270](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1270 demo
./bin/ara1270 funil exemplo/candidatos.json
./bin/ara1270 grafico assets/grafico.svg
./bin/ara1270 serve   # http://127.0.0.1:12700
make check
```

## Demo determinista

```text
ARA 1270 — Recruitment Manager (demo, 2026-12-17)
- Applied     420 candidates  conv 100.0%  2 avg days
- Screened    210 candidates  conv  50.0%  4 avg days
- Interview    84 candidates  conv  40.0%  7 avg days
- Final        28 candidates  conv  33.3%  5 avg days
- Offer        14 candidates  conv  50.0%  3 avg days
- Hired        11 candidates  conv  78.6%  2 avg days
hire rate 2.6% · bottleneck Final (33.3%) · 23 avg days total
```

## Ejemplo de entrada

[`exemplo/candidatos.json`](exemplo/candidatos.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1270","porta":12700}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/funil` | análisis principal (cuerpo JSON) |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, offline, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Un organizador local de conteos agregados que tú aportas — no guarda datos personales de candidatos. No evalúa candidatos, no filtra currículos ni sustituye a profesionales de RR. HH., y las decisiones de contratación deben seguir la ley aplicable y las normas antidiscriminación.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
