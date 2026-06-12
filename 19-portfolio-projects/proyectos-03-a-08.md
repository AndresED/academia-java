# Proyectos 3-8 — Especificaciones resumidas

Documentos completos expandibles con Cursor. Cada uno incluye arquitectura, roadmap, HUs y definición técnica.

---

## Proyecto 3 — API Empresarial (Órdenes)

**Mes:** 6-7 · **Stack:** Spring Boot, validation, Problem Details, OpenAPI

- Bounded context: Orders (create, cancel, list paginated).
- Capas: controller → application service → domain → JPA.
- NFR: p95 < 200ms local, structured logging JSON.
- HU clave: "Como operador cancelo pedido PENDING antes de fulfillment."

---

## Proyecto 4 — Plataforma Autenticación

**Mes:** 8 · **Stack:** Spring Security 6, JWT, refresh tokens, BCrypt

- Registro/login, roles USER/ADMIN.
- JWT access 15m + refresh 7d rotatable.
- Comparar con Nest Passport + JWT strategy.
- NFR: rate limit login, no passwords en logs.

---

## Proyecto 5 — Microservicios

**Mes:** 10 · **Stack:** Spring Cloud Gateway, Eureka, OpenFeign, Resilience4j

- Servicios: catalog, cart, checkout.
- Circuit breaker en checkout → inventory.
- Config Server centralizado.
- Diagrama de despliegue Docker Compose mínimo.

---

## Proyecto 6 — CQRS + DDD

**Mes:** 9 · **Stack:** Hexagonal, commands/queries separados, domain events

- Agregado Order con invariantes.
- Command: PlaceOrderHandler.
- Query: OrderSummaryProjection (read model in-memory o PG separado).
- Comparar con @nestjs/cqrs.

---

## Proyecto 7 — Sistema Distribuido

**Mes:** 11 · **Stack:** Kafka, Saga orchestration, idempotency keys

- Flujo: OrderPlaced → ReserveInventory → CapturePayment.
- Compensaciones documentadas.
- Outbox pattern para publicación eventos.

---

## Proyecto 8 — SaaS Multi-tenant

**Mes:** 11 · **Stack:** tenant_id column, TenantContext, filter Hibernate

- Aislamiento lógico por tenant.
- Admin global vs admin tenant.
- Tests: tenant A no ve datos tenant B.

---

Para capstone completo ver [proyecto-09-enterprise-final.md](proyecto-09-enterprise-final.md).
