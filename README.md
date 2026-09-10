# API de Operaciones con Lenguajes, AFD y AFN

## Información del proyecto

**Materia:** Lenguajes de Computación  
**Proyecto:** Servicio web para operaciones con lenguajes y evaluación de autómatas  
**Lenguaje:** Python  
**Framework:** FastAPI  
**Servidor:** Uvicorn  

# Autor

**Juan Pablo Ruiz**
**Matricula:** 192034
**Materia:** Lenguajes de Computación  
**Semestre:** Otoño 2026
---

## Descripción

Este proyecto consiste en una API desarrollada con **Python y FastAPI** para realizar diferentes operaciones relacionadas con lenguajes formales y autómatas finitos.

La API cuenta con endpoints para realizar operaciones entre lenguajes, así como dos evaluadores de autómatas:

- AFD — Autómata Finito Determinista
- AFN — Autómata Finito No Determinista

Los evaluadores reciben la información del autómata mediante un objeto JSON y procesan una cadena para determinar si pertenece o no al lenguaje reconocido por el autómata.

---

## Tecnologías utilizadas

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- itertools
- Swagger UI

---

## Instalación

### 1. Clonar o descargar el proyecto

Abrir una terminal en la carpeta donde se encuentra el proyecto.

### 2. Instalar las dependencias

Ejecutar:

```bash
pip install fastapi uvicorn
```

También se puede utilizar:

```bash
python -m pip install fastapi uvicorn
```

---

## Ejecución

Para iniciar el servidor:

```bash
uvicorn main:app --reload
```

Una vez iniciado, la API estará disponible en:

```text
http://127.0.0.1:8000
```

La documentación interactiva de Swagger se encuentra en:

```text
http://127.0.0.1:8000/docs
```

Desde Swagger se pueden probar todos los endpoints de la aplicación.

---

# Endpoints

## 1. Unión

### `GET /union`

Realiza la unión entre dos lenguajes.

### Parámetros

- `L`: elementos del primer lenguaje separados por comas.
- `M`: elementos del segundo lenguaje separados por comas.

### Ejemplo

```text
/union?L=a,b,c&M=b,c,d
```

### Resultado esperado

```json
{
  "operacion": "union",
  "L": ["a", "b", "c"],
  "M": ["b", "c", "d"],
  "resultado": ["a", "b", "c", "d"]
}
```

---

# 2. Intersección

### `GET /interseccion`

Obtiene los elementos que pertenecen simultáneamente a los dos lenguajes.

### Ejemplo

```text
/interseccion?L=a,b,c&M=b,c,d
```

### Resultado

```json
{
  "operacion": "interseccion",
  "L": ["a", "b", "c"],
  "M": ["b", "c", "d"],
  "resultado": ["b", "c"]
}
```

---

# 3. Diferencia

### `GET /diferencia`

Obtiene los elementos que pertenecen a `L` pero no pertenecen a `M`.

### Ejemplo

```text
/diferencia?L=a,b,c&M=b,c,d
```

### Resultado

```json
{
  "operacion": "diferencia",
  "L": ["a", "b", "c"],
  "M": ["b", "c", "d"],
  "resultado": ["a"]
}
```

---

# 4. Concatenación

### `GET /concatenar`

Realiza la concatenación entre dos lenguajes.

Cada elemento de `L` se concatena con cada elemento de `M`.

### Ejemplo

```text
/concatenar?L=a,b&M=x,y
```

### Resultado

```json
{
  "operacion": "concatenacion",
  "L": ["a", "b"],
  "M": ["x", "y"],
  "resultado": ["ax", "ay", "bx", "by"]
}
```

---

# 5. Complemento de un lenguaje

### `POST /lenguajes/complemento`

Calcula el complemento de un lenguaje tomando como referencia un alfabeto y una longitud máxima.

### JSON de entrada

```json
{
  "L": ["a", "ab"],
  "M": [],
  "sigma": ["a", "b"],
  "resultado": [],
  "k": 2
}
```

### Parámetros

| Parámetro | Descripción |
|---|---|
| `L` | Lenguaje del cual se obtiene el complemento |
| `M` | Segundo lenguaje |
| `sigma` | Alfabeto |
| `resultado` | Campo utilizado para almacenar resultados |
| `k` | Longitud máxima de las cadenas del universo |

---

# 6. Cerradura de Kleene

### `POST /lenguajes/Kleene`

Calcula las cadenas generadas mediante concatenaciones sucesivas de un lenguaje hasta una longitud determinada por `k`.

### JSON de entrada

```json
{
  "L": ["a", "b"],
  "M": [],
  "sigma": [],
  "resultado": [],
  "k": 3
}
```

La cadena vacía `""` pertenece al resultado de la cerradura.

---

# 7. Evaluador de AFD

### `POST /afd`

Este endpoint permite evaluar una cadena utilizando un **Autómata Finito Determinista (AFD)**.

El evaluador recibe:

- Conjunto de estados.
- Alfabeto.
- Tabla de transición.
- Estado inicial.
- Estados finales.
- Cadena que se desea evaluar.

En un AFD, para cada combinación de **estado y símbolo** existe como máximo una transición.

---

## JSON de entrada

```json
{
  "estados": ["q0", "q1"],
  "alfabeto": ["a", "b"],
  "transiciones": {
    "q0": {
      "a": "q1",
      "b": "q0"
    },
    "q1": {
      "a": "q0",
      "b": "q1"
    }
  },
  "inicial": "q0",
  "finales": ["q0"],
  "cadena": "abba"
}
```

---

## Funcionamiento

El evaluador comienza en el estado inicial:

```text
q0
```

Después procesa la cadena símbolo por símbolo.

Para la cadena:

```text
abba
```

el recorrido es:

```text
q0 → q1 → q1 → q1 → q0
```

Como el estado final es `q0` y este pertenece al conjunto de estados finales, la cadena es aceptada.

---

## Respuesta

```json
{
  "operacion": "AFD",
  "cadena": "abba",
  "estado_inicial": "q0",
  "recorrido": [
    "q0",
    "q1",
    "q1",
    "q1",
    "q0"
  ],
  "estado_final": "q0",
  "estados_finales": ["q0"],
  "aceptada": true
}
```

El campo:

```json
"aceptada": true
```

indica que la cadena pertenece al lenguaje reconocido por el AFD.

---

# 8. Evaluador de AFN

### `POST /afn`

Este endpoint permite evaluar una cadena utilizando un **Autómata Finito No Determinista (AFN)**.

A diferencia del AFD, un AFN puede tener múltiples estados posibles después de leer un símbolo.

Por esta razón, las transiciones reciben una lista de posibles estados.

---

## JSON de entrada

```json
{
  "estados": ["q0", "q1", "q2"],
  "alfabeto": ["a", "b"],
  "transiciones": {
    "q0": {
      "a": ["q0", "q1"],
      "b": ["q0"]
    },
    "q1": {
      "a": [],
      "b": ["q2"]
    },
    "q2": {
      "a": ["q2"],
      "b": ["q2"]
    }
  },
  "inicial": "q0",
  "finales": ["q2"],
  "cadena": "ab"
}
```

---

## Funcionamiento

El AFN comienza en:

```text
q0
```

Al leer `a`, puede encontrarse en:

```text
q0, q1
```

Posteriormente, al leer `b`, existen diferentes posibilidades.

Una de ellas permite llegar a:

```text
q2
```

Como `q2` pertenece al conjunto de estados finales, la cadena es aceptada.

---

## Respuesta

```json
{
  "operacion": "AFN",
  "cadena": "ab",
  "estado_inicial": "q0",
  "recorrido": [
    ["q0"],
    ["q0", "q1"],
    ["q0", "q2"]
  ],
  "estados_finales": ["q2"],
  "estados_finales_alcanzados": ["q2"],
  "aceptada": true
}
```

El AFN acepta la cadena si **al menos una de las posibilidades termina en un estado final**.

---

# Diferencia entre AFD y AFN

| Característica | AFD | AFN |
|---|---|---|
| Transiciones | Una transición por símbolo | Puede tener varias |
| Estados posibles | Uno | Uno o varios |
| Evaluación | Un único recorrido | Múltiples posibilidades |
| Estado final | Debe terminar en un estado final | Al menos una posibilidad debe terminar en un estado final |
| Endpoint | `/afd` | `/afn` |

---

# Estructura del proyecto

```text
Lenguaje de computacion/
│
├── main.py
├── README.md
└── requirements.txt
```

## `main.py`

Contiene:

- Configuración de FastAPI.
- Modelos de datos.
- Operaciones con lenguajes.
- Generación del universo.
- Complemento.
- Cerradura de Kleene.
- Evaluador de AFD.
- Evaluador de AFN.

---

# Documentación automática

FastAPI genera automáticamente una interfaz para probar los endpoints.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# Objetivo del proyecto

El objetivo es implementar un servicio web capaz de realizar operaciones sobre lenguajes formales y evaluar cadenas mediante autómatas finitos.

Los endpoints `/afd` y `/afn` permiten aplicar los conceptos de **Autómata Finito Determinista** y **Autómata Finito No Determinista** mediante una API REST desarrollada con FastAPI.

---
