# Laboratorio — Motor de Gestión de Empleados

> **Mes 2** · Módulos 03-java-avanzado + 04-colecciones

## Contexto empresarial

HR tech startup necesita motor de nómina lite para calcular bonuses por departamento antes de integrar SAP.

## Problema

Reglas de negocio dispersas en Excel; requieren motor extensible con Collections + Streams.

## Requerimientos funcionales

1. CRUD empleados (id, nombre, dept, salario base).
2. Filtros: por departamento, rango salarial.
3. Agregaciones: promedio salarial por dept, top 5 salarios.
4. Bonus: 10% si dept=ENGINEERING y antigüedad > 2 años (enum + LocalDate).
5. Export resumen a CSV (Files API).

## Requerimientos no funcionales

- Usar Streams para agregaciones (no loops imperativos salvo justificación).
- Records para DTOs de lectura.
- Optional para búsquedas por id.
- Excepciones de dominio tipadas.

## Restricciones

- Java 21, Maven.
- Sin Spring (preparación mes 5).

## Criterios de aceptación

- [ ] Tests JUnit para reglas bonus (mes 4 retroactivo OK).
- [ ] Sin nulls expuestos en API pública del motor.
- [ ] Complejidad documentada de operaciones principales.

## Entregables

Repo + README + diagrama de flujo de cálculo bonus.

## Rúbrica

| Criterio | Peso |
|----------|------|
| Uso idiomático Collections/Streams | 30% |
| Modelo dominio | 25% |
| Manejo errores | 15% |
| Legibilidad | 15% |
| CSV export | 15% |
