from models.inside_temperature_model import InsideTemperatureModel

class InsideTemperatureService:

    def __init__(self):
        self._latest_temperature = None

    def save_temperature(self, temperature: InsideTemperatureModel):
        self._latest_temperature = temperature
        return temperature

    def get_latest_temperature(self):
        return self._latest_temperature
