# MCP server Psího hotelu Chýně

[English](README.md) | Česky

Psí hotel Chýně se nachází v Chýni u Prahy v České republice. Jeho veřejný server využívá protokol MCP (Model Context Protocol) a poskytuje informace o hotelu, ověřuje dostupnost, počítá orientační ceny a odesílá nezávazné poptávky.

## Adresa a způsob připojení

- Web hotelu: [psihotelchyne.cz](https://psihotelchyne.cz)
- Adresa MCP: `https://psihotelchyne.cz/mcp`
- Přenos: MCP Streamable HTTP s protokolem JSON-RPC 2.0 přes HTTP POST
- Přístup: Přihlášení ani klíč API nepotřebujete.
- Hlavičky požadavku: `Content-Type: application/json` a `Accept: application/json, text/event-stream`
- Typ obsahu odpovědi: `application/json`

## Nástroje

| Nástroj | Název | Jen pro čtení | Popis |
| --- | --- | --- | --- |
| `get_hotel_info` | Informace o hotelu | Ano | Vrátí služby hotelu, pokoje s cenami za 24 hodin v Kč, velikostní kategorie psů, pravidla sezóny a příplatky, kontaktní údaje a odkazy na poptávkový formulář, ceník a podmínky. |
| `check_availability` | Ověření dostupnosti | Ano | Zjistí, ve kterých dnech zadaného období je služba plně obsazená nebo uzavřená. |
| `get_price_quote` | Orientační výpočet ceny | Ano | Vrátí orientační cenu pro každý pokoj jako rozpětí od `czk` do `czkMax` podle termínu, počtu psů a známých údajů o velikosti, hárání a agresivitě vůči jiným psům. Součástí je dostupnost ve stejném termínu. |
| `send_inquiry` | Odeslání nezávazné poptávky | Ne | Odešle hotelu nezávaznou poptávku za osobu, kterou zastupujete. |

Aktuální ceny zjistíte pomocí `get_hotel_info`.

**Nevolejte `send_inquiry` na zkoušku. Nástroj odešle hotelu skutečnou poptávku.**

## Přidání serveru do klienta MCP

V klientovi MCP přidejte vzdálený server, vyberte Streamable HTTP a zadejte adresu podle této ukázkové konfigurace serveru.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Příklady požadavků HTTP

### Inicializace

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Výpis nástrojů

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Orientační výpočet ceny

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```

## Pravidla pro agenty AI

- Server používejte jen na žádost osoby, která chce zjistit informace o službách hotelu pro svého psa nebo některou z nich poptat.
- Než zavoláte `send_inquiry`, ukažte dané osobě souhrn poptávky a požádejte o výslovný souhlas. Až po jeho udělení nastavte `confirmedByUser` na `true`.
- Vyžádejte si telefonní číslo a e-mailovou adresu dané osoby. Oba údaje jsou povinné. Nikdy si je nevymýšlejte.
- Údaje o psovi, včetně povahy, kousání, hárání a očkování, přebírejte přímo od dané osoby. Pole vyplňujte jen podle údajů, které vám sdělila.
- Zeptejte se, zda chce daná osoba dostávat novinky hotelu e-mailem. Pokud je odmítne, nastavte `newsletterOptOut` na `true`.
- Poptávku odešlete jednou. Pokud ji server odmítne, řiďte se jeho pokyny k opravě polí nebo k tomu, jak dlouho počkat před dalším pokusem.
- Cenová rozpětí uvádějte jako orientační. Konečnou cenu potvrdí hotel.
- Ověřením dostupnosti, výpočtem ceny ani odesláním poptávky nevzniká rezervace. Poptávka je nezávazná a hotel na ni odpoví telefonicky nebo e-mailem.

## Podrobnosti

- [Parametry nástrojů a jejich odpovědi](docs/tools.md)
- [English version](README.md)

## Licence

Na dokumentaci se vztahuje licence Apache-2.0. Viz LICENSE.
