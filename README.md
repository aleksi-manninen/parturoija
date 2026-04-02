# Anonymisointi

Paikallinen työkalu haastattelujen ja kokousmuistioiden anonymisointiin ennen LLM-analyysiä (Claude, Cursor, Gemini).

Tunnistaa ja korvaa nimet, organisaatiot, paikat, sähköpostit, puhelinnumerot, henkilötunnukset ja muut tunnistetiedot yhtenäisillä tunnisteilla kuten `[PERSON-1]`, `[ORG-1]`.

## Pikaohje

```bash
# Asennus
./setup_helper.sh

# Aktivoi ympäristö
source .venv/bin/activate

# Anonymisoi tiedosto
anonymize haastattelu.txt

# Esikatsele tunnistukset
anonymize haastattelu.txt --dry-run

# Selainpohjainen käyttöliittymä
anonymize --web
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
anonymize haastattelu.txt

# Määritä tulostiedostot
anonymize haastattelu.txt -o anon.txt --save-mapping kartta.json

# Esikatsele mitä tunnistetaan
anonymize haastattelu.txt --dry-run --verbose

# Käytä aiempaa kartoitusta johdonmukaisuuden vuoksi
anonymize haastattelu2.txt --mapping kartta.json

# Lisää kiellettyjen sanojen lista
anonymize haastattelu.txt --deny-list sanat.txt

# Englanniksi
anonymize interview.txt --lang en
```

### Selainpohjainen käyttöliittymä

```bash
anonymize --web
```

Avaa selaimen osoitteeseen `http://127.0.0.1:7860`.

### Kiellettyjen sanojen lista

Luo tekstitiedosto, jossa on yksi termi per rivi:

```
Aurora
Project Phoenix
Tarmo
Reaktor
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
2. Anonymisoi: `anonymize litterointi.txt`
3. Tarkista: lue anonymisoitu teksti nopeasti läpi
4. Analysoi: syötä anonymisoitu teksti LLM-työkaluun

## Kehitys

```bash
make dev        # Asenna kehitysriippuvuudet
make test       # Aja testit
make web        # Käynnistä web UI
```
