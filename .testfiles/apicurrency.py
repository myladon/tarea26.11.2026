# 1. UML -> POO


# 2. Conexion con la base de datos
import os
from dotenv import load_dotenv
load_dotenv()
import requests


class APICurrency:
    """Cliente para currencyapi.net (API v2)."""

    def __init__(self, token):
        self.__base_url = "https://currencyapi.net/api/v2/rates"
        self.__token = token

    def obtener_tasas(self, base_currency: str):
        payload = {
            "key": self.__token,  # currencyapi.net recibe la key como parametro "key"
            "base": base_currency.upper(),
            "output": "JSON",
        }
        response = requests.get(
            url=self.__base_url,
            params=payload
        )
        data = response.json()
        return data


api_currency = APICurrency(token=os.getenv("token_currency_api"))


def main():
    while True:
        base = "USD"

        monto_texto = input(
            f"Cantidad de {base.upper()} a convertir (ej: 100 o 25.50), Escriba 'exit' para Salir: "
        ).strip()
        if monto_texto.lower() == "exit":
            print("Saliendo del programa")
            break

        # Validar que la cantidad sea un numero positivo
        try:
            monto = float(monto_texto)
        except ValueError:
            print("Cantidad invalida. Usa solo numeros, con punto para los decimales (ej: 25.50).")
            continue
        if monto <= 0:
            print("La cantidad debe ser mayor que 0.")
            continue

        destino = input(
            "Monedas destino separadas por coma (ej: CLP,EUR) o Enter para todas: "
        ).strip()
        if destino.lower() == "exit":
            print("Saliendo del programa")
            break

        resultado = api_currency.obtener_tasas(base_currency=base)

        # Si la respuesta no es valida (key incorrecta, base invalida, etc.)
        if not resultado.get("valid") or "rates" not in resultado:
            print("Error de la API:", resultado)
            continue

        tasas = resultado["rates"]

        if destino:
            codigos = [c.strip().upper() for c in destino.split(",") if c.strip()]
        else:
            codigos = list(tasas.keys())

        for codigo in codigos:
            if codigo in tasas:
                convertido = monto * tasas[codigo]
                print(f"{monto:,.2f} {resultado['base']} = {convertido:,.4f} {codigo}")
            else:
                print(f"{codigo}: moneda no encontrada")


main()
