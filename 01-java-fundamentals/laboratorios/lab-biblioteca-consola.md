# Laboratorio — Sistema de Gestión de Biblioteca (Consola)

> **Módulo:** 01-java-fundamentals + 02-poo · **Mes 1** · Duración: 2-3 semanas (paralelo a días 11-20)

## Contexto empresarial

Una cadena regional de bibliotecas municipales necesita un **MVP de consola** para gestionar catálogo, usuarios y préstamos antes de integrar un ERP. El equipo legacy está en Java; tu misión como nuevo backend es prototipar el núcleo de dominio.

## Problema

No existe software unificado: Excel + papel. Se requiere modelo de dominio claro exportable luego a Spring Boot.

## Requerimientos funcionales

1. **Libros:** ISBN, título, autor, copias disponibles.
2. **Usuarios:** id, nombre, email, límite de préstamos concurrentes.
3. **Préstamos:** registrar préstamo/devolución; calcular días en préstamo.
4. **Búsqueda:** por título o autor (case insensitive).
5. **Menú consola:** CRUD mínimo + listados.

## Requerimientos no funcionales

- Código en paquetes: `domain`, `application`, `infrastructure` (consola), `Main`.
- Sin frameworks (Java puro).
- Validaciones de negocio en dominio (no en `main`).
- Preparado para tests unitarios (JUnit en mes 4).

## Restricciones

- Java 21+, Maven o Gradle.
- Persistencia en memoria (Map/List); sin BD.
- Sin Spring.

## Criterios de aceptación

- [ ] No compila si reglas de negocio violadas (usar excepciones de dominio).
- [ ] Usuario no puede exceder límite de préstamos.
- [ ] No prestar libro sin copias.
- [ ] Devolución idempotente (devolver dos veces → error claro).
- [ ] README con diagrama de clases (ASCII o Mermaid).

## Entregables

1. Repo Git con historial de commits semánticos.
2. README: cómo ejecutar, decisiones de diseño.
3. Diagrama UML simplificado.
4. Demo en video 2 min (opcional, portfolio).

## Rúbrica de evaluación

| Criterio | Peso | Excelente (4) | Aceptable (2) | Insuficiente (0) |
|----------|------|---------------|---------------|------------------|
| Modelo de dominio | 25% | Entidades ricas, invariantes | Anemic models | Lógica en main |
| POO | 25% | Herencia/interfaces donde procede | Solo clases planas | Código procedural |
| Paquetes | 15% | Separación clara | Mezcla parcial | Todo en default |
| Validación | 15% | Excepciones dominio tipadas | Strings de error | Sin validación |
| Legibilidad | 10% | Nombres de dominio | Nombres técnicos | Código opaco |
| Documentación | 10% | ADR + diagrama | README básico | Sin docs |

**Aprobado:** ≥ 70/100. Usa [feedback-template.md](../../feedback-template.md) al entregar.

---

## Extensiones (reto senior)

- Patrón Repository in-memory con interfaces en domain.
- Enum `BookCategory` y filtros.
- Pequeño CLI con `Scanner` vs menú numérico.
