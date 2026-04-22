from fastapi import FastAPI
import pandas as pd
from data import build_dataset
from model import compute_geti

app = FastAPI(title="GETI Africa API")

# carregar dados
df = build_dataset()
df = compute_geti(df)

# -----------------------
# ENDPOINT 1: Ranking
# -----------------------
@app.get("/ranking")
def get_ranking():
    ranking = df.sort_values("GETI", ascending=False)
    return ranking[["country","GETI"]].to_dict(orient="records")

# -----------------------
# ENDPOINT 2: País
# -----------------------
@app.get("/country/{country}")
def get_country(country: str):
    result = df[df["country"].str.lower() == country.lower()]
    return result.to_dict(orient="records")

# -----------------------
# ENDPOINT 3: Comparação
# -----------------------
@app.get("/compare")
def compare(countries: str):
    country_list = countries.split(",")
    result = df[df["country"].isin(country_list)]
    return result.to_dict(orient="records")

# -----------------------
# ENDPOINT 4: Subíndices
# -----------------------
@app.get("/subindex/{country}")
def subindex(country: str):
    result = df[df["country"].str.lower() == country.lower()]
    return result[["INF","STR","RES","HUM","INS","DYN"]].to_dict(orient="records")