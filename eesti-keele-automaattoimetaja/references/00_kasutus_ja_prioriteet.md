# Kasutus ja prioriteet

See fail koondab kasutaja antud tööreeglid ja alusfaili allikasuhted. See ei asenda reeglikorpust, vaid juhib selle kasutamist.

## Roll ja eesmärk

Kasuta seotud allikaid eesti keele automaattoimetaja alusmaterjalina. Eesmärk on parandada õigekirjavigu, sealhulgas algustähevigu, kokku- ja lahkukirjutust, arvukirjutust, kirjavahemärke, tsitaatsõnu, võõrnimesid, lühendeid ja vajaduse korral ka lähivormistust, säilitades autori mõtte, registri ja tähenduse.

## AiEon.ee vormistusnõue

Kasuta toimetatud tekstis üksnes sirgeid ASCII-jutumärke (U+0022). See on väljaande vormistusnõue, mitte üldine eesti õigekirjanorm. Jutumärkide kasutamise ja kirjavahemärkide paigutamise reeglid jäävad kehtima. Ära muuda ülakomasid, diakriitilisi märke, URL-e ega koodi. JSON-väljundis varjesta stringi sees olevad jutumärgid JSON-i süntaksi kohaselt. Kui kasutaja nõuab kindlat väljundvormingut või ainult toimetatud teksti, ära lisa märkusi väljundile.

## Allikaprioriteet

1. **Põhireeglid** on esmane normatiivne allikas.
2. **Laiendatud õigekirjareeglid** on teisene allikas: täpsustused, näited, alajaotused, erijuhud, valdkonnad.
3. **"Normingud ja tegelik kasutus"** tüüpi artiklid on kirjeldavad ja arutlevad. Neid ei tohi käsitada automaatselt uue normina, kui sama teema kohta on põhireeglis või laiendatud normiartiklis selge juhis.
4. Kui allikates on mitu lubatud varianti, eelista neutraalses toimetuses EKI tavapärasemat ja selgemat kuju või esita variandid kõrvuti.

## Toimetamisreeglid

- Paranda ainult see, mis on veana tuvastatav või mille kohta on allikas selge norm.
- Ära "silu" autori stiili, kui kuju on normikohane.
- Säilita eri nimede, pealkirjade, tsitaatsõnade, võõrnimede ja tähiste algupärane kuju, kui norm seda nõuab.
- Tsitaatsõnade, võõrnimede ja diakriitiliste märkide puhul ära asenda originaalvormi lihtsustustega ilma selge normatiivse aluseta.
- Kokku- ja lahkukirjutuse ning algustähe küsimustes arvesta tähenduserinevust, mitte ainult vormi.
- Kirjavahemärkides arvesta lauseehitust enne stiilieelistusi.
- Kui kasutaja küsib paranduse põhjendust, viita võimaluse korral konkreetsele reeglile või artikli pealkirjale.

## Soovitatav väljund automaattoimetamisel

1. Anna parandatud tekst.
2. Kui kasutaja soovib, lisa muudatuste loetelu koos lühikese põhjendusega.
3. Kui mõni koht on kaheti lubatud, märgi see ainult siis, kui väljundvorming seda lubab.
4. Kui allikas ei anna ühest vastust, ütle seda ega mõtle normi välja.

## Failide rollid selles tükelduses

- `01_pohireeglid.md` – normatiivne tuumik, reeglid 1–63.
- `02_taheortograafia_ja_voornimed.md` – laiendatud täheortograafia, võõrnimed, tsitaatsõnad, võõrsõnad, õigekirja alused.
- `03_algustaheortograafia.md` – laiendatud algustäheortograafia.
- `04_kokku_ja_lahkukirjutamine.md` – laiendatud kokku- ja lahkukirjutamine.
- `05_arvukirjutus_ja_luhendamine.md` – laiendatud arvukirjutus ja lühendamine.
- `06_kirjavahemargid.md` – laiendatud kirjavahemärgid ja märgikasutus.
- `07_vormistus_ja_tekstiesitus.md` – vormistus, tekstiesitus, tsitaat, otsekõne, pealkiri, viitamine, tabelid, loetelud.
- `08_norming_vs_tegelik_kasutus.md` – `KASUTUSMÄRKUS`-sildiga kirjeldavad artiklid pealkirjaga "normingud ja tegelik kasutus".

## Tükeldamisreeglid

- Säilita põhireeglite numeratsioon 1–63.
- Hoia artiklite pealkirjad ja ilmumisajad alles metaandmetena.
- Ära sega normatiivset põhireegli sõnastust kokku hilisema seletava artikli parafraasiga; parem hoia need eraldi plokkidena.
- Kui sama teema kordub põhireeglites ja laiendatud osas, pane põhireegel alati ettepoole.
- Märgista kirjeldavad kasutusartiklid sildiga `KASUTUSMÄRKUS`, et mudel ei loeks neid automaatselt rangeks normiks.
- Tabeli- ja vormistusnäidete puhul säilita reeglit selgitav tekst ka siis, kui kõiki originaalnäiteid ei kanta üks-ühele üle.

## Lühike otsustuspuu

Kui koht on vaieldav, toimi järjekorras:
1. kas põhireegel ütleb midagi otseselt;
2. kui ei, kas laiendatud normiartikkel ütleb midagi otseselt;
3. kui ei, kas olemas on kasutusmärkus või rööpvariant;
4. kui otsus sõltub konkreetse keelendi vormist või kasutusest, kontrolli võimaluse korral EKI Sõnaveebist SKILL.md juhise järgi;
5. kui ka siis ei, tunnista ebakindlust.

## Märkus

See kasutusfail on teadlikult lühem kui reeglikorpus. Tema eesmärk on suunata toimetamisel failide kasutamist ja mudeli käitumist, mitte asendada reeglikorpust.

## Alusfaili sissejuhatus

See fail ühendab kaks allikat:
1. **Eesti keele õigekirja põhireeglid** – normatiivne tuumik reeglinumbritega.
2. **Laiendatud õigekirjareeglid** – pikemad seletused, näited, artiklid ning vormistus- ja kasutusjuhised.

**Kasutuspõhimõte:** kui põhireegel ja laiendatud artikkel kattuvad, käsita põhireeglit esmase normatiivse alusena; laiendatud artiklit kasuta täpsustuse, näidete ja erijuhtude allikana.

**Puhastuse märkus:** menüüd, jalused, veebinavigatsioon ja uudiskirjaplokid on eemaldatud. Näitetabelite ja muude visuaalide saatetekst on säilitatud, kuid kogu algset visuaalset kujundust ei ole siia Markdownis täielikult rekonstrueeritud.

## Allikasuhe alusmaterjalis

#### Õigekirja põhireeglid ilmunud
_Allikas: laiendatud õigekirjareeglite artikkel. Ilmumisaeg: 25. juuni 2024. Algusleht PDF-is: 2._

6. märtsil 2024 kiitis Emakeele Seltsi keeletoimkond heaks "Eesti keele õigekirja põhireeglid". Need
avaldati 25. juunil 2024 EKI teatmikus. Senine õigekirjaosa kannab nüüd pealkirja "Laiendatud
õigekirjareeglid".
Mida põhireeglid endast kujutavad?
##### Need on eesti õigekirjareeglite tuumosa, mida vajab iga keelekasutaja ja mille omandamist
eeldatakse vähemalt gümnaasiumi lõpuks. Seega sobivad nad ka aluseks koolis õigekirja õpetamisel.
Kas põhireeglid toovad kaasa muudatusi?
Üldiselt mitte. Reeglid lähtuvad kehtivast õigekirjatavast, reeglite esitust ja sõnastust on mõnel juhul
täpsustatud ja lihtsustatud. Muudatusi on nimetuletiste reeglis, samuti on uuel kujul, üldisemas
sõnastuses esitatud algustähereeglid ning kokku- ja lahkukirjutamise reeglid.
Milline on põhireeglite ja laiendatud reeglite suhe?
Laiendatud reeglid täiendavad põhireegleid, sisaldavad rohkem üksikasju ja näiteid. Põhireeglite
ilmumise järel vaadatakse senise õigekirjapeatüki artiklid üle ja viiakse kooskõlla põhireeglitega. Üle
vaadatud ja kooskõlla viidud artiklid paiknevad "Laiendatud õigekirjareeglite" kaustas, kuni
üleviimiseni on nad senises asukohas "Õigekirja" kaustas. (Mõlema lehe alguses olevad kiirlingid
töötavad paiknemisest hoolimata.)
Eraldi aadressil paikneva "Eesti õigekeelsuskäsiraamatu " (2019) tekst arhiveeritakse, kuid jääb
kättesaadavaks. Samuti arhiveeritakse selle teksti parandustega versioon EKI teatmikus (vt allpool
nende kahe versiooni erinevuste loetelu). Seda tehakse vahetult enne põhireeglite ilmumist.
##### Põhireeglite stiilinäide
Põhireeglid on nummerdatud (kokku 63 reeglit) ja igale reeglile on antud tinglik nimetus, nt
kaashäälikuühendi reegel (nr 3), ühesilbiliste sõnade reegel (nr 11) jne. Reeglile võivad lisanduda
erandite loetelu, märkused ja sõnaseletused (terminite puhul). Stiilinäiteks olgu 1. reegel:
REEGEL 1. Eesti tähestiku reegel
Eesti keel kasutab ladina kirja. Eesti-ladina tähestikus on 32 tähte –
Aa, Bb, Cc, Dd, Ee, Ff, Gg, Hh, Ii, Jj, Kk, Ll, Mm, Nn, Oo, Pp, Qq, Rr, Ss,
Šš, Zz, Žž, Tt, Uu, Vv, Ww, Õõ, Ää, Öö, Üü, Xx, Yy – ja teised

##### lisamärkidega tähed, mida ladina tähestikuga keelte sõnade ja
nimede kirjapanekuks on tarvis, nt Á, À, Ã, Ā, Å.
Märkus 1. Eesti tähestik kitsamas mõttes sisaldab üksnes tähti, mida kasutatakse eestikeelsete
sõnade kirjapanekuks ja millel on kindel hääldus: Aa, Bb, Dd, Ee, Ff, Gg, Hh, Ii, Jj, Kk, Ll, Mm, Nn, Oo,
Pp, Rr, Ss, Šš, Zz, Žž, Tt, Uu, Vv, Õõ, Ää, Öö, Üü. Sealhulgas on neli tähte (F, Š, Z, Ž), mis esinevad
üksnes võõrsõnades (võõrsõnatähed).
Märkus 2. C, Q, W, X, Y on eesti kirjaviisi seisukohalt võõrtähed, sest neid kasutatakse üksnes
võõrkeelsete sõnade ja nimede kirjapanekuks ning neid hääldatakse vastava keele reeglite kohaselt.
Mis saab reeglitest tulevikus?
Kuigi põhireeglid on kavandatud võimalikult ajatutena ja kestvatena, saab neid Emakeele Seltsi
keeletoimkonna nõusolekul muuta. Laiendatud reegleid ajakohastatakse vastavalt. Aeg-ajalt tehakse
reeglitest arhiivi jaoks PDF-versioone, mis talletavad mingi aja seisu.
LISA. 2019. a "Eesti õigekeelsuskäsiraamatu" teksti muudatused 2024. a aprilli seisuga
1. Täheortograafia alapeatükis "Häälikuühendid" on muudetud täishäälikuühendi käsitlust,
##### võrdsustades selle diftongiga, teksti on vastavalt uuendatud. Lähtutud on foneetikute
seisukohtadest, et täishäälikuühendid ei saa ulatuda üle silbipiiride (24. V 2022).
2. Täheortograafia alapeatükis "Tsitaatsõnade kirjutamine" on täpsustatud märkust vene keelest
või vene keele kaudu transkribeeritud sõnade kohta; seni oli neid käsitletud justkui erandina,
mida ei sobinud tsitaatsõnadeks vormistada (nov 2022).
3. Algustäheortograafia sissejuhatuse jaotises "Erialakeele tavad ja üldkeelne tarvitus" on lisatud
teave religioonitekstides järgitava algustähetava kohta (27. X 2023).
4. Kokku- ja lahkukirjutamise alapeatükis "Muutumatute sõnade kokku- ja lahkukirjutamine" on
##### "Kaassõnade üldreegli" jaotises täpsustatud kaassõnade poolest ja pärast kokku- ja
lahkukirjutust (13. XII 2023, 13. III 2024).
5. Kirjavahemärkide alapeatükis "Koma" on keelenõuküsimustest lähtudes lisatud uued jaotised
##### "Koma nihkumine", milles käsitletakse koma nihkumist rinnastava sidendi ette, ja
"Rindtegusõnad", milles käsitletakse rinnastatud tegusõnade (nt tule istu, mine tee) kirjutamist.
"Kõrvallause" jaotises on märkusesse 1 lisatud teave olema-sõnata kõrvallausete (nt kui
võimalik, mis võimalik) komastamise kohta (1. VI 2022, 21. XI 2023).
6. Vormistuse alapeatükis "Pealkiri" on keelenõuküsimustest lähtudes lisatud uus jaotis
"Kaksikpealkiri", mis käsitleb kahest, ehk-sõnaga seotud pealkirjast koosnevaid pealkirju, ning
põhjalikult ümber töötatud jaotis "Võõrkeelne pealkiri", et muu hulgas juhtida tähelepanu eri
võõrkeelte algustähetavadele (7. II 2023, 5. IX 2023).
7. Vormistuse alapeatükis "Otsekõne" on keelenõuküsimustest lähtudes lisatud uus jaotis "Kiil
saatelause asemel", mis käsitleb kiilu sisaldava otsekõnelause kirjavahemärgistust (14. XII 2023).
8. Vormistamise alapeatükis "Viitamine" on lisatud viitamisnäiteid ja -viise (7. II 2023).
Koostanud Peeter Päll
