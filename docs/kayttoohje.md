# Anonymisointi — Käyttöohje

## Mikä tämä on?

Anonymisointi on paikallinen työkalu, joka poistaa henkilötiedot haastattelujen ja kokousmuistioiden teksteistä. Tämä mahdollistaa datan turvallisen analysoinnin tekoälytyökaluilla (Claude, Cursor, Gemini) ilman, että osallistujien tiedot vuotavat ulkoisiin palveluihin.

## Asennus

1. Avaa Terminal-sovellus
2. Siirry anonymisointi-kansioon: `cd polku/anonymisointi`
3. Aja asennusskripti: `./setup_helper.sh`
4. Odota, kunnes asennus on valmis

## Käyttö selainpohjaisen käyttöliittymän kautta

1. Avaa Terminal
2. Siirry anonymisointi-kansioon
3. Kirjoita: `.venv/bin/anonymize --web`
4. Selain avautuu automaattisesti osoitteeseen http://127.0.0.1:7860

### Käyttöliittymässä:

1. **Liitä teksti** tekstikenttään tai **lataa .txt-tiedosto**
2. Valitse **kieli** (suomi tai englanti)
3. Säädä **tunnistuskynnystä** tarvittaessa (oletusarvo 0.4 on hyvä aloitus)
4. Paina **Anonymisoi**
5. Kopioi anonymisoitu teksti tai lataa se tiedostona
6. Lataa kartoitustiedosto (JSON) talteen, jos haluat käyttää samoja tunnisteita myöhemmin

## Käyttö komentoriviltä

```bash
source .venv/bin/activate
anonymize haastattelu.txt
```

### Hyödyllisiä valitsimia:

- `--dry-run` — näyttää tunnistetut tiedot ilman korvaamista
- `--deny-list sanat.txt` — lisää aina korvattavat sanat
- `--mapping kartta.json` — käytä aiemman ajon kartoitusta
- `--lang en` — englanninkielinen teksti

## Mitä työkalu tunnistaa?

- Henkilöiden nimet
- Organisaatiot ja yritykset
- Paikkakunnat
- Sähköpostiosoitteet
- Puhelinnumerot (suomalaiset ja kansainväliset)
- Henkilötunnukset
- Päivämäärät
- URL-osoitteet

## Kiellettyjen sanojen lista

Jos työkalu ei tunnista jotain nimeä tai termiä automaattisesti, voit luoda tekstitiedoston, jossa on yksi sana per rivi:

```
Projekti Aurora
Reaktor
Tarmo
```

Käytä listaa: `anonymize haastattelu.txt --deny-list sanat.txt`

## Vinkkejä

- Käytä aina `--dry-run` -valitsinta ensin, jotta näet mitä tunnistetaan
- Tarkista anonymisoitu teksti silmämääräisesti ennen LLM-analyysiä
- Säilytä kartoitustiedosto (mapping JSON) turvassa — se sisältää alkuperäiset nimet
- Käytä samaa kartoitustiedostoa saman projektin eri haastatteluille johdonmukaisuuden vuoksi
