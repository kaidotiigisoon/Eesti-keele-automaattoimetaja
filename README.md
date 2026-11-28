# Eesti keele automaattoimetaja

Tehisintellekti oskus (*skill*), mis toimetab eestikeelset teksti ja vastab õigekirjaküsimustele.

Oskus on loodud kunagise ChatGPT Custom GPT „Eesti keele automaattoimetaja“ põhjal.

## Mida oskus teeb

Oskus parandab:

- õigekirja ja täheortograafiat;
- algustähti;
- kokku- ja lahkukirjutust;
- arvukirjutust ja lühendeid;
- tsitaatsõnu ja võõrnimesid;
- kirjavahemärke;
- vajaduse korral lähivormistust.

Oskus säilitab autori mõtte, tooni ja registri. Oskus parandab ainult seda, mille kohta reegel annab selge aluse.

## Kuidas kasutada

Kirjuta näiteks:

- „Toimeta see tekst.“ – saad parandatud teksti.
- „Selgita parandusi.“ – saad ka muudatuste loetelu ja viited reeglitele.

## Paigaldamine

### Claude (claude.ai või Claude'i töölauarakendus)

1. Laadi alla kaust `eesti-keele-automaattoimetaja` ja paki see ZIP-failiks.
2. Ava **Settings → Capabilities → Skills**.
3. Laadi ZIP-fail üles.

### Claude Code

1. Kopeeri kaust `eesti-keele-automaattoimetaja` kausta `~/.claude/skills/`.
2. Käivita Claude Code uuesti.

### ChatGPT ja Codex

Fail `agents/openai.yaml` sisaldab seadistust OpenAI toodete jaoks.

## Kausta ülesehitus

```
eesti-keele-automaattoimetaja/
├── SKILL.md                  – oskuse juhised ja tööpõhimõtted
├── agents/openai.yaml        – OpenAI seadistus
├── assets/icon.svg           – ikoon
├── lookup/knowledge-index.json
└── references/               – reeglifailid
    ├── 00_kasutus_ja_prioriteet.md
    ├── 01_pohireeglid.md     – esmane normatiivne alus
    ├── 02_…07_*.md           – laiendatud reeglid teemade kaupa
    └── 08_norming_vs_tegelik_kasutus.md – kirjeldavad kasutusmärkused
```

## Litsents

Repo enda osa on [MIT litsentsi](LICENSE) all. Seda võid vabalt kasutada, muuta ja jagada. Säilita autoriõiguse märge.

MIT litsents ei kehti kausta `references/` failidele `01_` kuni `08_`. Need on EKI tekstid. Täpsemalt loe failist [LICENSE](LICENSE).

## Allikad ja autoriõigus

Kaustas `references/` olevad reeglitekstid (failid `01_`–`08_`) põhinevad Eesti Keele Instituudi (EKI) materjalidel:

- „Eesti keele õigekirja põhireeglid“ – Eesti Keele Instituut;
- EKI teatmik. Eesti õigekeelsuskäsiraamat. Eesti Keele Instituut 2022–. https://eki.ee/teatmik/

Nende tekstide autoriõigus kuulub nende autoritele ja Eesti Keele Instituudile. Selle repo autor ei väida, et need tekstid on tema looming.

Kui oled õiguste omaja ja soovid, et mõni fail eemaldataks, ava palun *issue* või võta ühendust repo autoriga.

Ametlikud ja ajakohased reeglid leiad aadressilt https://eki.ee/teatmik/.

## Hoiatus

Oskus on abivahend. Tehisintellekt võib eksida. Kontrolli olulised otsused EKI ametlikest allikatest või EKI Sõnaveebist.
