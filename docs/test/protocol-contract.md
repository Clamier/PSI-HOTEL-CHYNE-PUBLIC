# Protokol, kontrakty a produkční read-only kontroly

Endpoint https://psihotelchyne.cz/mcp, Streamable HTTP, JSON-RPC 2.0. Dokumentovaný příklad používá 2025-06-18; skutečné podporované verze zjistit z implementace a testovat podle příslušné specifikace.

| Skupina | Scénáře |
|---|---|
| Inicializace | initialize, negotiation, capabilities, serverInfo.version, notifications/initialized (202 bez těla pro dokumentovanou verzi) |
| JSON-RPC | ID, neplatný JSON, neznámá metoda/nástroj, notifikace, batch odmítnutí 400 dle changelogu |
| Transport | POST, Content-Type, Accept, MCP-Protocol-Version, GET/DELETE a sessions pouze dle podpory, timeout, UTF-8, paralelní čtení |
| Schémata | tools/list, čtyři nástroje, inputSchema/outputSchema, structuredContent, anotace a tituly |
| Chyby | Protokolová vs. nástrojová chyba; odmítnutí pouze text a isError bez structuredContent (regrese 2.9.0) |
| Hotel info | Kontakty, služby, pokoje, CZK, velikosti, sezóna, příplatky, odkazy, bez neveřejných údajů |
| Parita | MCP vs REST OpenAPI, stdio vs MCP, docs/tools.md vs tools/list, CZ/EN dokumentace |
| Discovery | robots.txt, llms.txt, sitemap, registry záznam, odkazy, deklarované endpointy |
| Infrastruktura | DNS, TLS, WAF/nginx, zachování hlaviček, zákaz přístupu k admin, dynamická data bez nežádoucí cache |
| Kompatibilita | TypeScript a Python SDK, MCP Inspector, raw JSON-RPC, podporované Node verze |

Produkční testy používají pouze get_hotel_info, check_availability, get_price_quote a protokolová čtení. Neporovnávat dynamickou dostupnost jako neměnnou hodnotu; při změně mezi voláními označit výsledek jako neprůkazný. Pevné fixture pro přesné porovnání. Verzi porovnávat s changelogem s ohledem na webové release bez MCP změn. Reálné AI klienty ověřovat samostatně, SDK test není důkaz chování platformy.

Regrese 2.11.0: ověřit zastaralé popisy deposit/depositCzk v tools/list proti deposit.rule a aktuálním podmínkám. Changelog popisuje nesoulad, aktuální produkční stav nebyl ověřen.
