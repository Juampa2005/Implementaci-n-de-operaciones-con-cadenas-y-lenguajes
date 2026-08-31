# Operaciones con Cadenas y Lenguajes

## Identificación

- **Nombre:** Juan Pablo Ruiz
- **No. de cuenta:** 192034
- **Actividad:** Operaciones con cadenas y lenguajes
- **Lenguaje:** Python
- **Framework:** FastAPI

## Datos iniciales

**Alfabeto:**

Σ = {a, b}

**Lenguajes:**

L = {λ, a, b}

M = {b, aa}

## Operaciones de conjuntos

### 1. L ∪ M

**Resultado:**

{λ, a, b, aa}

### 2. L ∩ M

**Resultado:**

{b}

### 3. L − M

**Resultado:**

{λ, a}

### 4. M − L

**Resultado:**

{aa}

## Operaciones sobre cadenas

### 5. L · M

**Resultado:**

{b, aa, ab, aaa, bb, baa}

### 6. M · L

**Resultado:**

{b, ba, bb, aa, aaa, aab}

### 7. M²

**Resultado:**

{bb, baa, aab, aaaa}

## Clausura de Kleene

### 8. L*

Primeros 8 elementos:

{λ, a, b, aa, ab, ba, bb, aaa}

### 9. M*

Primeros 8 elementos:

{λ, b, aa, bb, aab, baa, bbb, aaaa}

## Combinación

### 10. (LM) ∪ (M* ∩ L²)

L² = {λ, a, b, aa, ab, ba, bb}

M* ∩ L² = {λ, b, aa, bb}

**Resultado final:**

{λ, b, aa, ab, bb, aab, ba, baa}

## Endpoints utilizados

```text
/cadenas/concatenar/{x}/{y}
/cadenas/potencia/{x}/{n}

/lenguajes/union
/lenguajes/interseccion
/lenguajes/diferencia