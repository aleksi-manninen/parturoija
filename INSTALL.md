# Anonymisointi - Asennusohje / Installation Guide

## Lataa / Download

1. Mene [Releases](../../releases/latest) -sivulle
2. Lataa DMG-tiedosto Macisi mukaan:
   - **Apple Silicon** (M1/M2/M3/M4): `Anonymisointi-arm64.dmg`
   - **Intel Mac**: `Anonymisointi-x86_64.dmg`

> Etkö tiedä kumpi? Valitse  > Tietoja tästä Macista. Jos "Siru" kohdassa lukee "Apple M1/M2/M3/M4", valitse arm64. Muuten valitse x86_64.

## Asennus

1. Avaa ladattu `.dmg`-tiedosto
2. Vedä **Anonymisointi** Ohjelmat-kansioon tai suorita suoraan

## Ensimmäinen käynnistys (Gatekeeper)

Koska sovellusta ei ole allekirjoitettu Apple Developer -tilillä, macOS näyttää varoituksen:

> "Anonymisointia ei voida avata, koska Apple ei voi tarkistaa sitä."

**Ohitus:**
1. Paina **Ctrl + klikkaa** (tai oikea-klikkaa) sovellusta
2. Valitse **Avaa**
3. Klikkaa **Avaa** avautuvassa dialogissa

Tämä tarvitsee tehdä vain kerran. Sen jälkeen sovellus avautuu normaalisti.

## Käyttö

1. Avaa **Anonymisointi**
2. Selaimesi avautuu automaattisesti osoitteeseen `http://127.0.0.1:8000`
3. Liitä teksti, valitse kieli, ja paina **Anonymisoi**
4. Lopettaaksesi: sulje terminaali-ikkuna tai paina Cmd+Q

## Vianetsinta

- **Sovellus ei avaudu**: Varmista että olet ladannut oikean arkkitehtuurin (arm64 / x86_64)
- **Selain ei avaudu**: Avaa manuaalisesti `http://127.0.0.1:8000`
- **Ongelma anonymisoinnissa**: Tarkista että teksti on oikealla kielellä (suomi/englanti)
