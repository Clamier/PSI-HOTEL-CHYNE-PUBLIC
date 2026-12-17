# Contributing / Jak přispět

[English](#english) | [Česky](#česky)

## English

You can write in English or Czech. Please follow the [code of conduct](CODE_OF_CONDUCT.md).

### Where to send a change

- **Anyone** can [search existing issues](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues) or [open an issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues/new/choose). Describe one problem per issue. For a documentation fix, link to the section and suggest replacement text. For code, you can include a patch and the test results.
- **Only repository collaborators** can open pull requests. Use the [pull request template](.github/PULL_REQUEST_TEMPLATE.md), link any related issue and describe what changes for the user.
- For [accessibility feedback](ACCESSIBILITY.md), a description of the barrier is enough. For a suspected vulnerability, follow [SECURITY.md](SECURITY.md) privately.

Issues and pull requests are public. Remove contact details, credentials and real inquiry data from examples, logs and screenshots. Direct hotel inquiries to [the hotel](https://psihotelchyne.cz/en).

### Before submitting

Keep the English and Czech versions of affected documents in sync. Check links and examples against the [tool reference](docs/tools.md).

The [example server](example-server) uses plain JavaScript modules on Node.js 20 or later, with no build step. Explain any new dependency. Include an automated test for every new or changed behaviour. Run these commands from the repository root before submitting code.

```sh
cd example-server
npm ci --ignore-scripts
npm test
```

The [Tests workflow](.github/workflows/test.yml) runs on Node.js 20, 22 and 24. It also checks local documentation links, issue templates and release metadata. To run these checks without publishing, choose **Actions → Tests → Run workflow** if you have write access.

The example reads live hotel data but must always simulate `send_inquiry`. Never test that tool on the live server. It sends a real inquiry.

By submitting a change, you confirm that you have the right to license it and do so under [AGPL-3.0-only](LICENSE) with the terms in [NOTICE.md](NOTICE.md).

## Česky

Pište česky nebo anglicky. Řiďte se prosím [kodexem chování](CODE_OF_CONDUCT.md#česky).

### Kam poslat změnu

- **Každý** může [projít existující hlášení](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues) nebo [založit issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-PUBLIC/issues/new/choose). V jednom hlášení řešte jeden problém. U opravy dokumentace přidejte odkaz na odstavec a navrhněte nové znění. U kódu můžete přiložit patch a výsledky testů.
- **Pull request mohou otevřít jen spolupracovníci repozitáře.** Vyplňte [šablonu](.github/PULL_REQUEST_TEMPLATE.md), odkažte na případné související issue a popište, co se pro uživatele změní.
- U [přístupnosti](ACCESSIBILITY.md#česky) stačí popsat překážku. Podezření na zranitelnost oznamte soukromě podle [SECURITY.md](SECURITY.md#česky).

Issues i pull requesty jsou veřejné. Z ukázek, výpisů a snímků obrazovky odstraňte kontaktní údaje, přístupové klíče a údaje ze skutečných poptávek. Poptávky pobytu posílejte [přímo hotelu](https://psihotelchyne.cz).

### Před odesláním

Pokud má upravovaný dokument českou i anglickou verzi, promítněte změnu do obou. Ověřte odkazy a porovnejte příklady s [popisem nástrojů](docs/tools.md).

[Ukázkový server](example-server) používá moduly JavaScriptu bez sestavování a vyžaduje Node.js 20 nebo novější. U nové závislosti vysvětlete, proč je potřeba. Každé nové nebo změněné chování pokryjte automatickým testem. Před odesláním kódu spusťte z kořene repozitáře tyto příkazy.

```sh
cd example-server
npm ci --ignore-scripts
npm test
```

[Workflow Tests](.github/workflows/test.yml) spouští testy na Node.js 20, 22 a 24. Kontroluje také místní odkazy v dokumentaci, šablony issues a údaje pro vydání. Pokud máte právo zápisu, můžete kontroly spustit bez vydání verze přes **Actions → Tests → Run workflow**.

Ukázkový server čte aktuální údaje hotelu, ale odeslání přes `send_inquiry` musí vždy jen simulovat. Na živém serveru tento nástroj nikdy netestujte. Odesílá skutečnou poptávku.

Odesláním změny potvrzujete, že ji smíte poskytnout pod licencí [AGPL-3.0-only](LICENSE) a že ji pod touto licencí poskytujete za podmínek v [NOTICE.md](NOTICE.md#česky).
