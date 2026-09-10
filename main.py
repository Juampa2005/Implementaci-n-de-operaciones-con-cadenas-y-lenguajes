from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
from pydantic import BaseModel
import itertools


# =========================================================
# CONFIGURACIÓN DE FASTAPI
# =========================================================

app = FastAPI(
    title="API de Operaciones con Lenguajes, AFD y AFN",
    description="API para operaciones con lenguajes y evaluación de AFD y AFN",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# MODELOS
# =========================================================

class Lenguaje(BaseModel):
    L: List[str] = []
    M: List[str] = []
    sigma: List[str] = []
    resultado: List[str] = []
    k: int = 3


class AFD(BaseModel):
    estados: List[str]
    alfabeto: List[str]
    transiciones: Dict[str, Dict[str, str]]
    inicial: str
    finales: List[str]
    cadena: str


class AFN(BaseModel):
    estados: List[str]
    alfabeto: List[str]
    transiciones: Dict[str, Dict[str, List[str]]]
    inicial: str
    finales: List[str]
    cadena: str


# =========================================================
# INICIO
# =========================================================

@app.get("/")
def inicio():
    return {
        "mensaje": "API de Operaciones con Lenguajes, AFD y AFN",
        "operaciones": [
            "/union",
            "/interseccion",
            "/diferencia",
            "/concatenar",
            "/lenguajes/complemento",
            "/lenguajes/Kleene",
            "/afd",
            "/afn"
        ]
    }


# =========================================================
# OPERACIONES CON LENGUAJES
# =========================================================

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


# =========================================================
# CONCATENACIÓN
# =========================================================

@app.get("/concatenar")
def concatenar(L: str, M: str):
    conjunto_L = set(L.split(","))
    conjunto_M = set(M.split(","))

    resultado = set()

    for x in conjunto_L:
        for y in conjunto_M:
            resultado.add(x + y)

    return {
        "operacion": "concatenacion",
        "L": list(conjunto_L),
        "M": list(conjunto_M),
        "resultado": list(resultado)
    }


# =========================================================
# UNIVERSO
# =========================================================

def generar_universo(sigma: set, k: int) -> set:
    universo = {""}

    for longitud in range(1, k + 1):
        for combinacion in itertools.product(sigma, repeat=longitud):
            universo.add("".join(combinacion))

    return universo


# =========================================================
# COMPLEMENTO
# =========================================================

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


# =========================================================
# CERRADURA DE KLEENE
# =========================================================

@app.post("/lenguajes/Kleene")
def kleene(parametro: Lenguaje):

    L = set(parametro.L)
    k = parametro.k

    resultado = {""}
    auxiliar = {""}

    for _ in range(k):
        auxiliar = concatenar_conjuntos(auxiliar, L)
        resultado = resultado.union(auxiliar)

    return {
        "operacion": "cerradura de Kleene",
        "L": parametro.L,
        "k": parametro.k,
        "resultado": list(resultado)
    }


def concatenar_conjuntos(L: set, M: set) -> set:
    resultado = set()

    for x in L:
        for y in M:
            resultado.add(x + y)

    return resultado


# =========================================================
# EVALUADOR DE AFD
# =========================================================

@app.post("/afd")
def evaluar_afd(afd: AFD):

    estado_actual = afd.inicial

    recorrido = [estado_actual]

    # Verificar que el estado inicial exista
    if estado_actual not in afd.estados:
        return {
            "operacion": "AFD",
            "error": "El estado inicial no existe en los estados del automata"
        }

    # Leer la cadena símbolo por símbolo
    for simbolo in afd.cadena:

        # Verificar que el símbolo pertenezca al alfabeto
        if simbolo not in afd.alfabeto:
            return {
                "operacion": "AFD",
                "cadena": afd.cadena,
                "aceptada": False,
                "error": f"El simbolo '{simbolo}' no pertenece al alfabeto"
            }

        # Verificar que exista una transición
        if estado_actual not in afd.transiciones:
            return {
                "operacion": "AFD",
                "cadena": afd.cadena,
                "aceptada": False,
                "error": f"No existen transiciones para el estado '{estado_actual}'"
            }

        if simbolo not in afd.transiciones[estado_actual]:
            return {
                "operacion": "AFD",
                "cadena": afd.cadena,
                "aceptada": False,
                "error": f"No existe transicion para {estado_actual} con '{simbolo}'"
            }

        # Cambiar de estado
        estado_actual = afd.transiciones[estado_actual][simbolo]

        recorrido.append(estado_actual)

    # Verificar si terminó en un estado final
    aceptada = estado_actual in afd.finales

    return {
        "operacion": "AFD",
        "cadena": afd.cadena,
        "estado_inicial": afd.inicial,
        "recorrido": recorrido,
        "estado_final": estado_actual,
        "estados_finales": afd.finales,
        "aceptada": aceptada
    }


# =========================================================
# EVALUADOR DE AFN
# =========================================================

@app.post("/afn")
def evaluar_afn(afn: AFN):

    estados_actuales = {afn.inicial}

    recorrido = [
        list(estados_actuales)
    ]

    # Verificar que el estado inicial exista
    if afn.inicial not in afn.estados:
        return {
            "operacion": "AFN",
            "error": "El estado inicial no existe en los estados del automata"
        }

    # Leer la cadena símbolo por símbolo
    for simbolo in afn.cadena:

        # Verificar que el símbolo pertenezca al alfabeto
        if simbolo not in afn.alfabeto:
            return {
                "operacion": "AFN",
                "cadena": afn.cadena,
                "aceptada": False,
                "error": f"El simbolo '{simbolo}' no pertenece al alfabeto"
            }

        nuevos_estados = set()

        # Revisar todas las posibilidades
        for estado in estados_actuales:

            if estado in afn.transiciones:

                if simbolo in afn.transiciones[estado]:

                    destinos = afn.transiciones[estado][simbolo]

                    for destino in destinos:
                        nuevos_estados.add(destino)

        estados_actuales = nuevos_estados

        recorrido.append(list(estados_actuales))

    # Un AFN acepta si AL MENOS UNO de los estados actuales
    # pertenece a los estados finales
    estados_finales_alcanzados = (
        estados_actuales.intersection(set(afn.finales))
    )

    aceptada = len(estados_finales_alcanzados) > 0

    return {
        "operacion": "AFN",
        "cadena": afn.cadena,
        "estado_inicial": afn.inicial,
        "recorrido": recorrido,
        "estados_finales": afn.finales,
        "estados_finales_alcanzados": list(estados_finales_alcanzados),
        "aceptada": aceptada
    }
