"""Scores payment instructions with rules loaded from a YAML file."""

from pathlib import Path

import requests
import yaml
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Contoso Risk Engine")

RULES_FILE = Path(__file__).with_name("rules.yaml")


class Instruction(BaseModel):
    payer: str
    payee: str
    amount: float
    currency: str


def load_rules() -> dict:
    with RULES_FILE.open(encoding="utf-8") as stream:
        return yaml.load(stream, Loader=yaml.FullLoader)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/score")
def score(instruction: Instruction) -> dict:
    rules = load_rules()
    points = 0
    if instruction.amount > rules["large_amount"]:
        points += 40
    if instruction.currency not in rules["usual_currencies"]:
        points += 25
    return {"score": points, "review": points >= rules["review_at"]}


def sanctions_check(name: str, service_url: str) -> bool:
    response = requests.get(service_url, params={"name": name}, timeout=5)
    response.raise_for_status()
    return bool(response.json().get("listed"))
