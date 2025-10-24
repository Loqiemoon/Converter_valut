from fastapi import FastAPI, HTTPException
from typing import Dict

app = FastAPI(title="Converter Currency", description="Простой конвертер валют с фиксированными курсами")
Currency: Dict[str, float] = {
    "USD": 1.0,
    "EUR": 0.93,
    "RUB": 90.0,
}

@app.get("/")
def root():
    return {"message": "Добро пожаловать в конвертер валют! Перейдите на /docs для тестирования API."}

@app.get("/convert")
def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
):

    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in Currency:
        raise HTTPException(status_code=400, detail=f"Валюта '{from_currency}' не поддерживается.")
    if to_currency not in Currency:
        raise HTTPException(status_code=400, detail=f"Валюта '{to_currency}' не поддерживается.")

    amount_in_usd = amount / Currency[from_currency]
    converted_amount = amount_in_usd * Currency[to_currency]

    return {
        "amount": amount,
        "from_currency": from_currency,
        "to_currency": to_currency,
        "converted_amount": round(converted_amount, 2)
    }