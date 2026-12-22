
# Inside Temperature API

## Projektbeskrivning

Detta projekt är en individuell vidareutveckling av
gruppuppgiften inom klimatövervakning.

Mitt ansvarsområde är inomhustemperatur. API:et är
utvecklat i Python med FastAPI och har som syfte att
ta emot, validera, spara och hämta temperaturmätningar.

## Funktionalitet

- Ta emot temperaturmätningar via POST.
- Validera inkommande mätdata.
- Spara den senaste giltiga temperaturmätningen.
- Hämta den senaste giltiga mätningen via GET.
- Avvisa ogiltiga mätningar med begripliga felmeddelanden.
- Bevara den senaste giltiga mätningen vid ogiltiga anrop.

Mätningen lagras i arbetsminnet och försvinner när
API:et stängs av eller startas om.

## Tekniker och verktyg

- Python
- FastAPI
- Pydantic
- Uvicorn
- Swagger UI
- ClimateRelay-applikation
- Visual Studio Code
- Git och GitHub

## Projektstruktur

```text
Python-Api/
├── models/
│   ├── __init__.py
│   └── inside_temperature_model.py
├── services/
│   ├── __init__.py
│   └── inside_temperature_service.py
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── Test_Results.md
```

### Models

Ansvarar för datamodellen och validering av
inkommande temperaturmätningar.

### Services

Ansvarar för lagring och hämtning av den senaste
giltiga temperaturmätningen.

### Main.py

Innehåller API:ets endpoints och kopplar samman
modellen och servicen. Hanterar även felsvar.

## Installation

Python behöver vara installerat på datorn.

Öppna projektmappen i Visual Studio Code och skapa
en virtuell miljö:

```powershell
python -m venv .venv
```

Aktivera den virtuella miljön i Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Installera FastAPI och Uvicorn manuellt:

```powershell
py -m pip install fastapi uvicorn
```

Alternativt kan samtliga projektberoenden installeras
direkt från requirements.txt:

```powershell
python -m pip install -r requirements.txt
```

## Starta API:et

Kör följande kommando i terminalen:

```powershell
python -m uvicorn main:app --reload
```

API:et är tillgängligt på:

http://127.0.0.1:8000

Swagger UI är tillgängligt på:

http://127.0.0.1:8000/docs

För att stoppa API:et, tryck på Ctrl + C i terminalen.

## API-endpoints

| HTTP-metod | Endpoint | Beskrivning |
|---|---|---|
| POST | /api/measurements/inside/temperature | Tar emot och sparar en giltig temperaturmätning. |
| GET | /api/measurements/inside/temperature/latest | Hämtar den senaste giltiga temperaturmätningen. |

## Exempel på giltig mätdata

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

## Valideringsregler

| Fält | Krav |
|---|---|
| deviceId | Obligatoriskt och får inte vara tomt eller enbart innehålla blanksteg. |
| type | Måste vara temperature. |
| location | Måste vara inside. |
| value | Måste vara ett ändligt numeriskt värde som är större än eller lika med noll. |
| unit | Måste vara °C. |
| timestamp | Måste vara en giltig tidsstämpel med tidszon. |

Samtliga sex fält är obligatoriska.

## HTTP-statuskoder

| Statuskod | Betydelse | Beskrivning |
|---|---|---|
| 200 | OK | Den senaste mätningen hämtades. |
| 201 | Created | En giltig mätning sparades. |
| 404 | Not Found | Ingen mätning finns sparad. |
| 422 | Unprocessable Entity | Inkommande data är ogiltig. |

### Svar när ingen mätning finns

Om ingen giltig temperaturmätning har tagits emot
returnerar GET-endpointen HTTP-statuskod 404 Not Found
med följande svar:

```json
{
  "detail": "No inside temperature measurement found."
}
```

## Testning

API:et har testats manuellt med Swagger UI.

Testningen omfattar giltiga och ogiltiga mätningar,
obligatoriska fält, validering, lagring och hämtning.

Totalt genomfördes 26 manuella testfall.

Testfall och testresultat finns dokumenterade i
[Test_Results.md](Test_Results.md)

## Användning av AI

ChatGPT har använts som stöd under utvecklingen
av projektet.

AI har använts för:

- Planering och projektstruktur.
- Kodförslag och kodimplementering.
- Förklaringar av Python, FastAPI och Pydantic.
- Utformning av valideringsregler.
- Framtagning av manuella testfall.
- Stöd vid testning och dokumentation.

Jag har själv arbetat med implementationen i Visual
Studio Code och genomfört den manuella testningen
av API:et i Swagger UI.
