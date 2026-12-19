# Plán automatizovaných testů MCP

Stav: návrh, nikoli implementované testy. Podklad: veřejný server.mjs 1.2.2, SDK 1.32.2, docs/tools.md a produkční changelog 2.11.0. Před implementací inventarizovat existující testy a workflows v obou repozitářích; neduplikovat je.

- [Ukázkový server](example-server.md)
- [Protokol a veřejná rozhraní](protocol-contract.md)
- [Obchodní pravidla](business-rules.md)
- [Poptávky a bezpečnost](inquiry-security.md)
- [CI a reporting](workflows.md)

## Zásady
Veřejné CI pouze GitHub-hosted, produkční MCP pouze read-only volání. Nikdy nevolat produkční send_inquiry. Interní testy výhradně v izolovaném prostředí se syntetickými daty, bez skutečných e-mailů a produkčních přístupů. Soukromé výsledky ani osobní údaje nepublikovat. Testy mají ověřovat nezávislé očekávání, nikoli kopírovat implementaci. Každý scénář má ID, vstup, očekávání, prioritu a výsledek. Změny testů a workflow podléhají review.
