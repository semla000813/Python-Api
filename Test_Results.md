
# Testdokumentation – Inomhustemperatur

## Syfte

Syftet med testningen är att kontrollera att API:et för
inomhustemperatur uppfyller de funktionella kraven.

Testningen omfattar mottagning, validering, lagring och
hämtning av temperaturmätningar.

## Testmiljö

- Programmeringsspråk: Python
- Ramverk: FastAPI
- Server: Uvicorn
- Utvecklingsmiljö: Visual Studio Code
- Testverktyg: Swagger UI
- Testmetod: Manuell testning
- Testdatum: 2026-12-22
- URL: http://127.0.0.1:8000/docs

## Endpoints

| HTTP-metod | Endpoint |
|---|---|
| POST | /api/measurements/inside/temperature |
| GET | /api/measurements/inside/temperature/latest |

## Förutsättningar

- Den virtuella miljön är aktiverad.
- FastAPI och Uvicorn är installerade.
- API:et är startat.
- Swagger UI är tillgängligt i webbläsaren.

## Giltig testdata

Följande JSON användes som grund för testningen.
Vid valideringstesterna ändrades eller togs ett fält
bort i taget.

```json
{
  "deviceId": "temp-inside-01",
  "type": "temperature",
  "location": "inside",
  "value": 22.5,
  "unit": "°C",
  "timestamp": "2026-12-04T08:15+01:00"
}
```

## Testfall och testresultat

| ID | Testfall | Testdata | Förväntat resultat | Faktiskt resultat | Status |
|---|---|---|---|---|---|
| TC-01 | GET utan sparad mätning | Ingen mätning | 404 Not Found | 404 | Godkänt |
| TC-02 | POST med giltig mätning | Giltig JSON | 201 Created | 201 | Godkänt |
| TC-03 | GET med sparad mätning | Sparad temperatur 22.5 | 200 OK, 22.5 °C | 200, 22.5 °C | Godkänt |
| TC-04 | Negativ temperatur | -2.5 | 422 | 422 | Godkänt |
| TC-05 | Tomt deviceId | "" | 422 | 422 | Godkänt |
| TC-06 | DeviceId med blanksteg | "   " | 422 | 422 | Godkänt |
| TC-07 | Temperatur som text | "abc" | 422 | 422 | Godkänt |
| TC-08 | Temperatur som numerisk text | "22.5" | 422 | 422 | Godkänt |
| TC-09 | Temperatur som boolean | true | 422 | 422 | Godkänt |
| TC-10 | Felaktig mätenhet | °F | 422 | 422 | Godkänt |
| TC-11 | Felaktig typ | humidity | 422 | 422 | Godkänt |
| TC-12 | Felaktig plats | outside | 422 | 422 | Godkänt |
| TC-13 | Ogiltig tidsstämpel | abc | 422 | 422 | Godkänt |
| TC-14 | Tidsstämpel utan tidszon | 2026-12-04T08:15 | 422 | 422 | Godkänt |
| TC-15 | Temperatur med null-värde | null | 422 | 422 | Godkänt |
| TC-16 | Ogiltigt numeriskt värde | NaN | 422 | 422 | Godkänt |
| TC-17 | Oändligt temperaturvärde | Infinity | 422 | 422 | Godkänt |
| TC-18 | Saknar deviceId | Fältet borttaget | 422 | 422 | Godkänt |
| TC-19 | Saknar type | Fältet borttaget | 422 | 422 | Godkänt |
| TC-20 | Saknar location | Fältet borttaget | 422 | 422 | Godkänt |
| TC-21 | Saknar value | Fältet borttaget | 422 | 422 | Godkänt |
| TC-22 | Saknar unit | Fältet borttaget | 422 | 422 | Godkänt |
| TC-23 | Saknar timestamp | Fältet borttaget | 422 | 422 | Godkänt |
| TC-24 | Giltig mätning bevaras efter ogiltiga anrop | GET efter valideringstester | 200 OK, 22.5 °C | 200, 22.5 °C | Godkänt |
| TC-25 | Ny giltig mätning ersätter tidigare mätning | 25.8 °C | POST 201, GET 200, 25.8 °C | 201, 200, 25.8 °C | Godkänt |
| TC-26 | Mottagning av mätdata från ClimateRelay | Inomhustemperatur från ClimateRelay | POST 201, GET 200 och giltig mätdata | 201, 200, 23.5 °C | Godkänt |


## Exempel på felsvar

Vid en negativ temperatur returnerar API:et statuskod
422 och ett felmeddelande som beskriver varför
mätningen avvisades.

```json
{
  "detail": [
    {
      "loc": [
        "body",
        "value"
      ],
      "msg": "Input should be greater than or equal to 0",
      "type": "greater_than_equal"
    }
  ]
}
```

## Sammanfattning av testresultat

| Resultat | Antal |
|---|---:|
| Genomförda testfall | 26 |
| Godkända testfall | 26 |
| Underkända testfall | 0 |

## Slutsats

Den manuella testningen visar att API:et kan ta emot,
validera, spara och hämta giltiga temperaturmätningar.

Ogiltiga mätningar avvisas med HTTP-statuskod 422
och begripliga felmeddelanden.

Testningen visar även att ogiltiga mätningar inte
ersätter den senaste giltiga mätningen och att en
ny giltig mätning ersätter den tidigare mätningen.

Samtliga genomförda testfall uppfyllde sina
förväntade resultat.

## Verifiering av installation och uppstart

Installationen verifierades i en ny virtuell miljö
för att säkerställa att projektet kan installeras
och startas enligt instruktionerna i README.md.

| Kontroll | Förväntat resultat | Faktiskt resultat | Status |
|---|---|---|---|
| Installation från requirements.txt | Samtliga beroenden installeras | Installationen lyckades | Godkänt |
| Start av API med Uvicorn | API:et startar utan fel | API:et startades | Godkänt |
| Tillgång till Swagger UI | Swagger öppnas och båda endpoints visas | Båda endpoints visas | Godkänt |

Installations- och startinstruktionerna har därmed
verifierats i en ny virtuell miljö.


## Integrationstest med ClimateRelay

API:et testades tillsammans med den tillhandahållna
relay-applikationen för att verifiera att verkliga
anrop från ClimateRelay kan tas emot och hanteras.

ClimateRelay startades med följande kommando:

```powershell
.\ClimateRelay.exe -type inside-temp -url "http://127.0.0.1:8000/api/measurements/inside/temperature"
```

API:et tog emot och accepterade mätdata med
HTTP-statuskod 201 Created.

Den senaste temperaturmätningen hämtades därefter
via GET-endpointen i Swagger UI.

Resultatet blev HTTP-statuskod 200 OK med ett
temperaturvärde på 23.5 °C.

Integrationstestet uppfyllde det förväntade resultatet.

