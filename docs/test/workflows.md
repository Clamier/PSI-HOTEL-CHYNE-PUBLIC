# GitHub Actions a reporting

Názvy jsou návrhy logických kontrol; po inventarizaci sloučit do existujících workflow, pokud je to účelné. Nevytvářet 20 YAML souborů jen kvůli počtu.

## Veřejný repozitář (GitHub-hosted)
| Workflow | Trigger |
|---|---|
| example-tests | push, PR |
| example-privacy | push, PR |
| mcp-protocol | denně, ručně |
| mcp-live | každých 30 min, read-only |
| mcp-contract | denně |
| mcp-api-parity | denně |
| mcp-compatibility | push, PR |
| mcp-regression | push, PR |
| mcp-mutation | týdně |
| mcp-security | push, PR, denně |
| documentation | push, PR |
| release-validation | release |

## Soukromý repozitář (izolovaný runner nebo dočasné GitHub prostředí)
| Workflow | Obsah |
|---|---|
| mcp-business-rules | pravidla služeb |
| mcp-pricing | ceny, zálohy |
| mcp-inquiry | validace a duplicity |
| mcp-database | integrita, souběh |
| mcp-privacy | PII, logy |
| mcp-recovery | fallback, výpadky |
| mcp-performance | p50/p95/p99, error rate, souběh, soak, RAM, CPU, spojení |
| mcp-integration | celé izolované rozhraní |

Rychlé deterministické kontroly při PR; těžké testy plánovaně nebo ručně. Zátěž, recovery a zápisy nikdy na produkci. Limity výkonu odvodit z požadavků služby, nikoli vymyšlených čísel.

## Implementace
Existující example-server: npm ci --ignore-scripts a npm test (node --test). Matice podporovaných Node verzí. Nástroje dle potřeby: MCP SDK/Inspector, Ajv, fast-check, StrykerJS, k6, Toxiproxy, actionlint, Lychee. Pin externích actions na ověřený commit SHA. permissions contents: read jako výchozí, timeout, concurrency, žádné secrets pro nedůvěryhodné PR, nepoužívat pull_request_target pro spuštění nedůvěryhodného kódu. Chránit testy i workflow pomocí review a rulesets. Povinné checks pouze stabilní deterministické testy; výpadek externí produkce evidovat samostatně.

## Reporting
JUnit/JSON artefakty a GitHub job summary. Export do lokální quality.db přes GitHub API s minimálními oprávněními. Evidovat run ID, commit SHA, test ID, výsledek, trvání, pokus, agent/task ID pokud známé, first-pass rate, time to green, potvrzené regrese, rework, coverage a mutation score. Selhání infrastruktury oddělit od vady kódu. Bez osobních údajů. Panel 7777 řešit v soukromém systému.

## Pořadí
1. Inventarizace existujících testů a workflow.
2. Bezpečnost simulace a deterministické testy.
3. Kontrakty, protokol, read-only monitoring.
4. Izolované obchodní a databázové testy.
5. Regrese, fuzz, mutation, recovery a výkon.
6. Reporting a povinné kontroly.

Dokumentace: https://modelcontextprotocol.io/specification/latest a https://docs.github.com/en/actions. Tento plán nebyl spuštěn ani ověřen proti soukromému zdrojovému kódu.
