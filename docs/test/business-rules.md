# Obchodní pravidla (izolovaná instance)

Použít pevný čas Europe/Prague, syntetický kalendář a nezávisle schválené cenové fixture. Ceny z README nejsou trvalé konstanty.

| Skupina | Scénáře a očekávání |
|---|---|
| Datum | Minulost, dnes, obrácený interval, stejný den, přestupný rok, neplatný formát, hranice měsíců/roku/DST, maximální interval |
| Kapacita | Volno, částečná obsazenost, plno, uzavřeno, změna po rezervaci/stornu, souběh |
| Agresivita | Pro 1–2 psy agresivita znamená VIP only; classic/premium/suite notOffered vip_only |
| Sezóna | Hranice včetně přechodu roku, season_variant, season_service |
| Počet psů | variant_dogs, dogsCovered, všechny pokoje |
| Návštěva | Dnes a neděle nepovolené; 09:00/19:00 mimo rozsah; 10:00/18:00 povolené při volné kapacitě; takenHours |
| Dostupnost | Absence ve fullDays nezaručuje nabídku; notOffered má přednost |
| Cena | Classic/Premium/Suite/VIP, daycare, meeting, 1 a více dní, počet účtovaných pokojů, CZK, zaokrouhlení |
| Rozpětí | Neznámá velikost/hárání, czkMax >= czk, range odpovídá nerovnosti, známé parametry dle pravidel |
| Příplatky | Sezóna, velikost, hárání, kalhotky jednou za pobyt, vložky za den, VIP all-inclusive, extra venčení mimo zahrnutý počet |
| Chybějící údaje | missing dog/field/ask pro size a heat, neznámé položky polí |
| Nabídky | Nepovolená varianta není v quotes, indicative true, meeting zdarma |
| Záloha | Povinná/nepovinná, zkrácená splatnost, rozpětí, null bez nabídky není důkaz nulové zálohy, deposit.rule |
| Parita | Dostupnost uvnitř quote vs samostatné volání, REST vs MCP, ceník a podmínky |

Doplnit property-based testy invariantů cen a intervalů. Každou opravenou chybu převést na regresní fixture. Ověřit hranice a očekávání podle aktuální soukromé implementace; tento dokument není audit této implementace.
