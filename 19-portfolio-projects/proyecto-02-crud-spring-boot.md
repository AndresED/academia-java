# Proyecto 2 — CRUD Spring Boot

## Arquitectura

```mermaid
flowchart LR
    Client --> Controller
    Controller --> Service
    Service --> Repository
    Repository --> PostgreSQL
```

Migración del dominio Biblioteca a API REST.

## Roadmap

| Semana | Entrega |
|--------|---------|
| 1 | Spring Initializr, entidades JPA |
| 2 | CRUD + validation |
| 3 | Exception handler + OpenAPI |
| 4 | Docker + Testcontainers |

## Historias de usuario

- CRUD libros con paginación.
- CRUD usuarios.
- OpenAPI documentado.

## Casos de uso

REST estándar: POST/GET/PUT/DELETE `/api/v1/books`.

## Definición técnica

- Spring Boot 3.x, Java 21
- PostgreSQL, Flyway
- MapStruct o manual mapper (DTO ≠ entity)
- `@ControllerAdvice` para errores

## Comparación NestJS

| NestJS | Spring Boot |
|--------|-------------|
| `@Controller()` | `@RestController` |
| `class-validator` | `@Valid` + jakarta.validation |
| Prisma | Spring Data JPA |
