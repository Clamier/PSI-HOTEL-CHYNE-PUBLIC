# Poptávky, soukromí a bezpečnost

Nikdy netestovat zápis na produkčním MCP. Izolovaná databáze, fake mailer, žádné reálné kontakty. confirmedByUser je deklarace klienta, nikoli důkaz skutečného souhlasu člověka.

| Skupina | Scénáře |
|---|---|
| Potvrzení | Chybí, false, řetězec, číslo, true |
| Kontakty | Jméno 0/120/121 znaků, telefon 0/40/41, e-mail validita a 160/161 |
| Pes | Jméno 0/60/61, plemeno 0/80/81, velikost 10/20/30 kg, plemeno s nejednoznačnou velikostí |
| Počet | dogCount -1/0/1/2/3/4/5/more, délka dogs, nad 2 ignorování záznamů dle pravidel |
| Odpovědi | sex, heat now/soon/no/male/unknown, bite yes/no, biteDog povinné po yes dle služby |
| Služby | stay vyžaduje variant, daycare časy, meeting bez odjezdu |
| Časy | 08:00/20:00, celé hodiny, daycare odjezd po příjezdu |
| Zpráva | 2000/2001/4000/4001 znaků; rozlišit schéma a formulář |
| Lokalizace | cs/en/de/es/fr/it/pl/sk/ru/uk/zh |
| Promo | 80/81 znaků, applied/not_applied/not_requested, opakování |
| Duplicity | Původní číslo, repeated, souběžné stejné požadavky |
| Newsletter | true odhlásí, false/vynechání zachová dřívější volbu |
| Výpadek | Primární DB, fallback, mailer, timeout a nejistý výsledek |
| Odmítnutí | Obsazené dny/hodiny, chybějící údaje, rate limit |

Bezpečnostní testy podle skutečných vstupních ploch: SQL/command injection, SSRF, path traversal, XSS, prototype pollution, header injection, Origin/DNS rebinding, nadměrné a hluboké JSON, rate limiting, únik stack trace/env/PII/interních adres, neveřejné nástroje, manipulace cen a dostupnosti. Aktivní skeny a fuzz pouze v izolaci. Prompt injection testovat jako nedůvěryhodný obsah a odděleně chování AI klienta. Kontrola závislostí, Gitleaks, CodeQL/Semgrep dle dostupnosti. Logy a artefakty nesmí obsahovat PII.
