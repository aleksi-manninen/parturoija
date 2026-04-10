# Parturoija

Paikallinen työkalu haastattelujen ja kokousmuistioiden anonymisointiin ennen LLM-analyysiä (Claude, Cursor, Gemini).

Tunnistaa ja korvaa nimet, organisaatiot, paikat, sähköpostit, puhelinnumerot, henkilötunnukset ja muut tunnistetiedot yhtenäisillä tunnisteilla kuten `[PERSON-1]`, `[ORG-1]`.

## Pikaohje

```bash
# Asennus
./setup_helper.sh

# Aktivoi ympäristö
source .venv/bin/activate

# Anonymisoi tiedosto
parturoi haastattelu.txt

# Esikatsele tunnistukset
parturoi haastattelu.txt --dry-run

# Selainpohjainen käyttöliittymä
parturoi --web
```

## Asennus

### Helppo asennus (macOS)

```bash
chmod +x setup_helper.sh
./setup_helper.sh
```

### Manuaalinen asennus

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[web]"
python -m spacy download fi_core_news_sm
python -m spacy download en_core_web_sm
```

## Käyttö

### CLI

```bash
# Perusanonymisointi
parturoi haastattelu.txt

# Määritä tulostiedostot
parturoi haastattelu.txt -o anon.txt --save-mapping kartta.json

# Esikatsele mitä tunnistetaan
parturoi haastattelu.txt --dry-run --verbose

# Käytä aiempaa kartoitusta johdonmukaisuuden vuoksi
parturoi haastattelu2.txt --mapping kartta.json

# Lisää kiellettyjen sanojen lista
parturoi haastattelu.txt --deny-list sanat.txt

# Englanniksi
parturoi interview.txt --lang en
```

### Selainpohjainen käyttöliittymä

```bash
parturoi --web
```

Avaa selaimen osoitteeseen `http://127.0.0.1:7860`.

### Kiellettyjen sanojen lista

Luo tekstitiedosto, jossa on yksi termi per rivi:

```
Aurora
Project Phoenix
Tarmo
Acme Oy
```

## Esimerkki

**Alkuperäinen:**
```
Matti Virtanen Acme Oy:stä sanoi, että Helsinki-pilotti alkaa ensi tiistaina.
Hänen numeronsa on 040 123 4567 ja sähköposti matti@acme.fi.
```

**Anonymisoitu:**
```
[PERSON-1] [ORG-1]:stä sanoi, että [GPE-1]-pilotti alkaa ensi tiistaina.
Hänen numeronsa on [FI_PHONE-1] ja sähköposti [EMAIL_ADDRESS-1].
```

## Työnkulku

1. Nauhoita ja litteroi paikallisesti (esim. MacWhisper)
2. Anonymisoi: `parturoi litterointi.txt`
3. Tarkista: lue anonymisoitu teksti nopeasti läpi
4. Analysoi: syötä anonymisoitu teksti LLM-työkaluun

## Kehitys

```bash
make dev        # Asenna kehitysriippuvuudet
make test       # Aja testit
make web        # Käynnistä web UI
```
