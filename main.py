from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from models.inside_temperature_model import InsideTemperatureModel
from services.inside_temperature_service import InsideTemperatureService


app = FastAPI(title="Inside Temperature API")

service = InsideTemperatureService()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = [
        {"loc": error["loc"], "msg": error["msg"], "type": error["type"]}
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": errors})

@app.post("/api/measurements/inside/temperature", status_code=201)
def post_temperature(temperature: InsideTemperatureModel):
    return service.save_temperature(temperature)

@app.get("/api/measurements/inside/temperature/latest")
def get_latest_temperature():
    temperature = service.get_latest_temperature()

    if temperature is None:
        raise HTTPException(
            status_code=404, 
            detail="No inside temperature measurements found."
            )

    return temperature

