# 1. UML -> POO


# 2. Conexion con la base de datos
import os
from dotenv import load_dotenv
import requests

load_dotenv()


class APIClima:
    def __init__(self, token):
        self.__base_url = "https://api.weatherapi.com/v1/current.json"
        self.__token = token

    def obtener_clima(self, location: str):
        payload = {"q": location, "lang": "es", "key": self.__token}
        response = requests.get(url=self.__base_url, params=payload)
        data = response.json()

        # WeatherAPI returns an "error" key for invalid locations, bad keys, etc.
        if "error" in data:
            return {"error": data["error"]["message"]}

        return {
            "ubicacion": f"{data['location']['name']}, {data['location']['country']}",
            "condicion": data["current"]["condition"]["text"],
            "temp_c": data["current"]["temp_c"],
            "sensacion_c": data["current"]["feelslike_c"],
            "prob_lluvia": data["current"].get("chance_of_rain"),
        }


api_clima = APIClima(token=os.getenv("WEATHERAPI"))


def main():
    while True:
        lugar = input("Ingrese el lugar de donde quiere obtener el clima: ")
        if lugar.strip().lower() == "exit":
            print("Saliendo del programa")
            break

        clima = api_clima.obtener_clima(location=lugar)

        if "error" in clima:
            print(f"Error: {clima['error']}")
            continue

        print(f"Ubicación: {clima['ubicacion']}")
        print(f"Condición: {clima['condicion']}")
        print(f"Temperatura: {clima['temp_c']} °C")
        print(f"Sensación térmica: {clima['sensacion_c']} °C")
        print(f"Probabilidad de lluvia: {clima['prob_lluvia']}%")


if __name__ == "__main__":
    main()