# Simulacro Mid Level — Java & Spring Boot

**Duración:** 45 min · **Formato:** 2 coding conceptuales + 3 teóricas

---

## Parte 1 — Teoría (15 min)

### P1
Explica checked vs unchecked exceptions. ¿Cuándo crear custom domain exceptions?

<details>
<summary>Guía evaluación mentor</summary>
Checked: compile-time (IOException). Unchecked: RuntimeException. Domain: reglas negocio, mapear a HTTP 4xx en capa REST. No usar checked en domain si no aporta recuperación.
</details>

### P2
¿Qué hace `@SpringBootApplication`?

### P3
HashMap vs ConcurrentHashMap en un cache in-memory de sesiones.

---

## Parte 2 — Diseño (15 min)

Diseña endpoints REST para gestión de tareas (TODO enterprise multi-usuario). Incluye códigos HTTP y validaciones.

---

## Parte 3 — Código (15 min)

Escribe pseudocódigo Java para invertir una lista sin modificar la original (inmutabilidad).

```java
// List<String> original → nueva lista invertida
```

---

## Autoevaluación

| Área | /10 |
|------|-----|
| Claridad | |
| Profundidad Java | |
| Spring awareness | |
| Comunicación | |

**Pasa Mid:** promedio ≥ 7
