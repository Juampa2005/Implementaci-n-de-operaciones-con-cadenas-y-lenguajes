from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from pydantic import BaseModel
import itertools

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Lenguaje(BaseModel):
    L: List[str] = []
    m: List[str] = []
    sigma: List[str] = []
    resultado: List[str] = []
    k: int = 3


@app.get("/")
def inicio():
    return {
        "mensaje": "API de Operaciones con Lenguajes",
        "operaciones": [
            "/union",
            "/interseccion",
            "/diferencia",
            "/lenguajes/complemento"
        ]
    }


@app.get("/union")
def union(L: str, M: str):
    conjunto_L = set(L.split(","))
    conjunto_M = set(M.split(","))

    resultado = conjunto_L.union(conjunto_M)

    return {
        "operacion": "union",
        "L": list(conjunto_L),
        "M": list(conjunto_M),
        "resultado": list(resultado)
    }


@app.get("/interseccion")
def interseccion(L: str, M: str):
    conjunto_L = set(L.split(","))
    conjunto_M = set(M.split(","))

    resultado = conjunto_L.intersection(conjunto_M)

    return {
        "operacion": "interseccion",
        "L": list(conjunto_L),
        "M": list(conjunto_M),
        "resultado": list(resultado)
    }


@app.get("/diferencia")
def diferencia(L: str, M: str):
    conjunto_L = set(L.split(","))
    conjunto_M = set(M.split(","))

    resultado = conjunto_L.difference(conjunto_M)

    return {
        "operacion": "diferencia",
        "L": list(conjunto_L),
        "M": list(conjunto_M),
        "resultado": list(resultado)
    }


@app.get("/concatenar")
def concatenar_lenguaje(L: set, M: set) -> set:
    resultado = set()

    for x in L:
        for y in M:
            resultado.add(x + y)

    return resultado


def generar_universo(sigma: set, k: int) -> set:
    universo = {""}

    for longitud in range(1, k + 1):
        for combinacion in itertools.product(sigma, repeat=longitud):
            universo.add("".join(combinacion))

    return universo


@app.post("/lenguajes/complemento")
def complemento_lenguajes(parametro: Lenguaje):

    universo = generar_universo(
        set(parametro.sigma),
        parametro.k
    )

    resultado = universo.difference(set(parametro.L))

    return {
        "operacion": "complemento de lenguaje",
        "L": parametro.L,
        "sigma": parametro.sigma,
        "k": parametro.k,
        "resultado": list(resultado)
    }


@app.post("/lenguajes/Kleene")
def Kleene(L: set, k: int):

    resultado = ("")
    auxiliar = ("")

    for _ in range(k):
        auxiliar = concatenar_lenguaje(auxiliar, L)
        resultado = resultado.union(auxiliar)

    return resultado
