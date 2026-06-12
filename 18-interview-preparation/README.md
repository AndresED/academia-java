# Preparación para Entrevistas

> Practicar semanalmente desde mes 3. 30-45 min/sesión.

## Estructura del módulo

| Nivel | Carpeta | Enfoque |
|-------|---------|---------|
| Mid | [mid-level/](mid-level/) | Java core, Spring Boot, SQL, REST |
| Senior | [senior-level/](senior-level/) | JVM, concurrencia, arquitectura, trade-offs |
| Staff | [staff-level/](staff-level/) | System design, org impact, RFCs |

## Temas transversales

- Java & JVM
- Spring & Hibernate
- Arquitectura (hexagonal, DDD, CQRS)
- Concurrencia & virtual threads
- Microservicios & resilience
- Kubernetes & AWS
- System design

## Formato de práctica

1. **Blind 45 min:** 1 pregunta técnica + 1 diseño.
2. **Graba audio** de tu respuesta; revisa muletillas.
3. Pide a Cursor: `Simula entrevista senior sobre [tema]`.

## Preguntas Mid (muestra)

1. ¿Diferencia entre `==` y `.equals()`?
2. ¿Qué es `@Transactional` y qué propagations conoces?
3. ¿Cómo validarías un DTO en Spring?
4. ¿Lazy vs eager en JPA?
5. Explica el ciclo de vida de un bean Spring.

## Preguntas Senior (muestra)

1. Diseña un sistema de pagos idempotente.
2. ¿Cómo diagnosticarías un memory leak en prod?
3. Trade-offs CQRS en equipo pequeño.
4. Circuit breaker vs retry — cuándo cada uno.
5. Virtual threads vs platform threads para tu API.

## Preguntas Staff (muestra)

1. RFC: migrar monolito NestJS a servicios Java — plan 18 meses.
2. Define SLOs para plataforma multi-tenant.
3. ¿Cómo alinear 4 equipos en bounded contexts?
4. Estrategia de deuda técnica post-M&A.
5. Capacity planning para Black Friday.

Ver simulacros completos en subcarpetas.
