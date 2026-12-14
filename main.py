
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from database import CountryDatabaseManager

app = FastAPI(
    title="Country Data Pipeline API",
    description="REST API for country information",
    version="1.0"
)

db = CountryDatabaseManager()


class Country(BaseModel):
    country_name: str = Field(min_length=1)
    capital: str
    population: int = Field(ge=0)
    area: float = Field(ge=0)


class CountryUpdate(BaseModel):
    capital: str
    population: int = Field(ge=0)
    area: float = Field(ge=0)


# GET ALL COUNTRIES
@app.get("/countries")
def get_all_countries():
    return db.get_all_countries()


# GET COUNTRY BY NAME
@app.get("/countries/{country_name}")
def get_country(country_name: str):
    country = db.get_country(country_name)

    if not country:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return country


# CREATE COUNTRY
@app.post("/countries", status_code=201)
def create_country(country: Country):
    try:
        return db.create_country(**country.model_dump())

    except Exception as e:
        if "UNIQUE constraint failed" in str(e):
            raise HTTPException(
                status_code=409,
                detail="Country already exists"
            )
        raise


# UPDATE COUNTRY
@app.put("/countries/{country_name}")
def update_country(country_name: str, country: CountryUpdate):

    existing = db.get_country(country_name)

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    updated = db.update_country(
        country_name,
        country.capital,
        country.population,
        country.area
    )

    return db.get_country(country_name)


# DELETE COUNTRY
@app.delete("/countries/{country_name}")
def delete_country(country_name: str):

    deleted = db.delete_country(country_name)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return {
        "message": f"{country_name} deleted successfully"
    }
