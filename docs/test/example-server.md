# Ukázkový server stdio

Použít existující node --test a createExampleServer(upstream), falešný upstream a počítadlo volání. Žádný nový framework není nutný.

| ID | Scénář | Očekávání |
|---|---|---|
| EX01 | Upstream přidá neznámý nástroj | Není v tools/list |
| EX02 | Volání neznámého nástroje | InvalidParams |
| EX03 | get_hotel_info s parametrem navíc | Odmítnutí, 0 upstream volání |
| EX04 | check_availability s e-mailem navíc | Odmítnutí, 0 volání |
| EX05 | get_price_quote s telefonem navíc | Odmítnutí, 0 volání |
| EX06 | Neplatné service a variant | Odmítnutí |
| EX07 | 2027-02-29, 2027-02-30, datum s časem | Odmítnutí |
| EX08 | 2028-02-29 | Přijetí formátu |
| EX09 | Desetinné dogs, mimo safe integer | Odmítnutí |
| EX10 | Neplatné sizes, bite, heat | Odmítnutí |
| EX11 | Prázdné položky polí | Přijetí jako neznámá odpověď |
| EX12 | listTools vyhodí výjimku | Bezpečná interní chyba |
| EX13 | callTool vyhodí výjimku | Bezpečná textová chyba |
| EX14 | Upstream isError a structuredContent | Zachovat text, odstranit structuredContent |
| EX15 | Import modulu | Bez síťového spojení |
| EX16 | Nedostupný upstream při startu | Exit 1, stderr bez citlivých detailů |
| EX17 | stdio komunikace | Žádné logy narušující stdout |
| EX18 | send_inquiry bez potvrzení, false, "true", 1 | Odmítnutí |
| EX19 | send_inquiry s true | Simulace, 0 upstream volání, žádné uložení |
| EX20 | Opakovaná simulace | Žádný skutečný zápis |
| EX21 | Anotace simulace | readOnlyHint true, destructiveHint false, popis simulace |
| EX22 | Platné read-only volání | Přesné předání argumentů a výsledku |

Prověřit záměrnou delegaci povinných from/to a rozsahu dogs na produkci. Záporné safe integer lokálně projde; produkční validace musí být otestována. Simulace není plná validace poptávky. Pevnou URL zvážit nahradit injektovatelným endpointem pro izolované procesní testy. Mutation testing musí odhalit odstranění ochrany proti předání poptávky.
