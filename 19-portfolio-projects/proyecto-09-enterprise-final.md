# Proyecto 9 — Enterprise Final (Capstone)

## Visión

Plataforma **B2B SaaS** de gestión de pedidos multi-tenant con:

- API REST + eventos Kafka
- CQRS en módulo de reporting
- OAuth2/OIDC
- PostgreSQL + Redis cache
- Despliegue EKS/ECS con Helm
- OpenTelemetry end-to-end

## Arquitectura C4 (Container)

```mermaid
flowchart TB
    subgraph clients
        Web[Web App]
        Partner[Partner API]
    end
    Gateway[API Gateway]
    Orders[Orders Service]
    Inventory[Inventory Service]
    Auth[Auth Service]
    Kafka[(Kafka)]
    PG[(PostgreSQL)]
    Redis[(Redis)]
    Web & Partner --> Gateway
    Gateway --> Orders & Inventory & Auth
    Orders --> Kafka
    Inventory --> Kafka
    Orders & Inventory --> PG
    Orders --> Redis
```

## Roadmap (Mes 12)

| Semana | Hito |
|--------|------|
| S45 | ADRs + monorepo/multi-module Maven |
| S46 | Servicios core + contratos |
| S47 | K8s + observabilidad |
| S48 | Demo + documentación hireable |

## Historias de usuario (muestra)

1. Tenant admin configura límites de pedidos.
2. Operador crea pedido con reserva de inventario.
3. Auditor consulta reporte CQRS (read model).
4. Sistema emite evento `OrderPlaced` para integraciones.

## Definición técnica

| Capa | Tecnología |
|------|------------|
| API | Spring Boot 3, Spring Security OAuth2 |
| Mensajería | Kafka, outbox pattern |
| Datos | PostgreSQL, Flyway, tenant_id column |
| Cache | Redis |
| Infra | Docker, Helm, AWS |
| Observabilidad | Micrometer, OTel, Grafana |

## Rúbrica capstone

Aprobado para portfolio senior: tests integración, ADRs, diagrama C4, CI/CD, sin secretos en repo, README con trade-offs documentados.

## Entrega mentor

Usar [feedback-template.md](../feedback-template.md) con prompt completo. Mínimo 80/100 para considerar programa completado.
