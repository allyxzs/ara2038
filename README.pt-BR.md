<p align="center"><img src="assets/demo.gif" alt="ARA 2038 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2038 logo" width="140"></p>

# ARA 2038 — Planejador de Drones de Detecção de Incêndios Florestais

**Planeja drones de vigia, detecção de fumaça e alertas de incêndio florestal: hectares que precisam de vigia versus capacidade de cobertura de drones e torres, setores de maior risco primeiro.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2038/actions/workflows/ci.yml/badge.svg)

## O que faz

Planeja drones de vigia, detecção de fumaça e alertas de incêndio florestal: hectares que precisam de vigia versus capacidade de cobertura de drones e torres, setores de maior risco primeiro.

Cada item traz `demand`, `capacity` e `urgency` (1–5). O planejador calcula utilização, folga, pontuação de prioridade (urgência × utilização), estado OK/atenção/crítico, totais e uma recomendação (ampliar, rebalancear ou monitorar).

- Unique dark premium dashboard: forest lookout towers, accent `#e879f9`
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 2038](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Python, standard library only.

```bash
./bin/ara2038 demo
./bin/ara2038 plan exemplo/items.json
./bin/ara2038 grafico assets/grafico.svg
./bin/ara2038 serve   # http://127.0.0.1:20380
make check
```

## Demo determinística

```text
$ ./bin/ara2038 demo
ARA 2038 — Wildfire Detection Drone Planner (demo, 2026-12-18)
... utilization, headroom, priority score and status per item (ha) ...
```

## Exemplo de entrada

Dados fictícios e fixos em [`exemplo/items.json`](exemplo/items.json), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2038","porta":20380}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/plan` | plan from JSON body `{"items":[...]}` |

## Testes

```bash
make check
```

Cobre a matemática do núcleo, validação, os três dicionários da UI (mesmas chaves), links dos READMEs e a API local.

## Privacidade

Local primeiro: escuta só em `127.0.0.1`, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências.

## Limites honestos

Apenas apoio ao planejamento, baseado só nos números que você fornece. Não lê sensores, não controla equipamentos e não substitui orientação profissional, de segurança, ambiental ou oficial. Dados da demo são fictícios e fixos (2026-12-18).

## Licença

MIT © 2026 allyxzs
