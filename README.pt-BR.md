<p align="center"><img src="assets/demo.gif" alt="ARA 1270 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1270 logo" width="120"></p>

# ARA 1270 — Gestor de Recrutamento

**O funil de candidatos etapa a etapa — conversões, gargalo e tempo até contratar, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1270/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1270 organiza processos e indicadores de recrutamento: candidatos por etapa viram conversões por etapa, taxa geral de contratação, etapa gargalo, perda de candidatos e dias médios totais pelo funil.

- Candidatos por etapa
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1270](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1270 demo
./bin/ara1270 funil exemplo/candidatos.json
./bin/ara1270 grafico assets/grafico.svg
./bin/ara1270 serve   # http://127.0.0.1:12700
make check
```

## Demo determinística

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

## Exemplo de entrada

[`exemplo/candidatos.json`](exemplo/candidatos.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1270","porta":12700}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/funil` | análise principal (corpo JSON) |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Um organizador local de contagens agregadas que você fornece — não guarda dados pessoais de candidatos. Não avalia candidatos, não tria currículos nem substitui profissionais de RH, e decisões de contratação devem seguir a lei aplicável e regras antidiscriminação.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
