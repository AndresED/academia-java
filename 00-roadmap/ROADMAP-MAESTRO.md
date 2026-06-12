# Roadmap Maestro — 12 Meses

> **240 días lectivos** (5 días/semana × 48 semanas). Ajusta el ritmo; no saltes fundamentos.

## Visión del programa

| Hito | Mes | Nivel resultante |
|------|-----|------------------|
| Java sólido + POO | 1-2 | Escribes Java idiomático |
| JVM + Testing | 3-4 | Debuggeas producción como senior |
| Spring Boot productivo | 5-7 | APIs REST + persistencia enterprise |
| Seguridad + Arquitectura | 8-9 | Sistemas modulares DDD/CQRS |
| Microservicios + Cloud | 10-11 | Despliegue K8s/AWS |
| Senior + Staff readiness | 12 | System design + portfolio completo |

---

## Mapa de fases → módulos

```
Fase 1  Fundamentos Java     → 01-java-fundamentals, 02-poo
Fase 2  Java Profesional     → 03-java-avanzado, 04-colecciones
Fase 3  JVM                  → 06-jvm, 05-concurrencia (intro)
Fase 4  Testing              → 07-testing
Fase 5  Spring Core          → 08-spring-core
Fase 6  Spring Boot          → 09-spring-boot
Fase 7  Persistencia         → 10-persistencia
Fase 8  Seguridad            → 11-seguridad
Fase 9  Arquitectura         → 12-arquitectura
Fase 10 Microservicios       → 13-microservicios
Fase 11 Cloud Native         → 14-cloud-native, 15-kubernetes
Fase 12 Senior               → 16-performance, 17-system-design
Transversal                  → 18-interview, 19-portfolio, 20-content, 21-eval, 22-cert
```

---

## Mes 1 — Fundamentos Java + inicio POO

**Objetivo mensual:** Configurar toolchain, dominar sintaxis Java, POO básica, proyecto Biblioteca.

**Proyecto del mes:** [Sistema de gestión de biblioteca](../01-java-fundamentals/proyectos/proyecto-biblioteca.md)

| Semana | Objetivo semanal | Días | Carpeta |
|--------|------------------|------|---------|
| S1 | JDK, IDE, Maven, tipos y operadores | D1-D5 | `01-java-fundamentals/semana-01/` |
| S2 | Control de flujo, métodos, arrays | D6-D10 | `01-java-fundamentals/semana-02/` |
| S3 | Clases, objetos, encapsulamiento | D11-D15 | `01-java-fundamentals/semana-03/` |
| S4 | Herencia, polimorfismo, abstracción | D16-D20 | `02-poo/semana-01/` |

**Evaluación:** `21-evaluations/mes-01-evaluacion.md`  
**Contenido marca personal:** `20-content-creation/mes-01/`

---

## Mes 2 — Java Profesional

**Objetivo mensual:** Collections, Streams, Optional, Generics, Records; motor de empleados.

| Semana | Objetivo | Días | Carpeta |
|--------|----------|------|---------|
| S5 | Collections Framework | D21-D25 | `04-colecciones/semana-01/` |
| S6 | Streams, Lambdas, Optional | D26-D30 | `03-java-avanzado/semana-01/` |
| S7 | Generics, Enums, Records | D31-D35 | `03-java-avanzado/semana-02/` |
| S8 | Excepciones, Annotations | D36-D40 | `03-java-avanzado/semana-03/` |

**Proyecto:** [Motor de gestión de empleados](../19-portfolio-projects/proyecto-01-consola-biblioteca.md) (evolución)

---

## Mes 3 — JVM y concurrencia intro

**Objetivo mensual:** Entender heap/stack, GC, profiling; optimización guiada.

| Semana | Días | Carpeta |
|--------|------|---------|
| S9-S10 | JVM, memoria, GC, class loaders | D41-D50 | `06-jvm/` |
| S11-S12 | Memory leaks, JFR, VisualVM, intro threads | D51-D60 | `06-jvm/`, `05-concurrencia/` |

**Proyecto:** Optimización app empresarial (`06-jvm/laboratorios/`)

---

## Mes 4 — Testing profesional

**Objetivo mensual:** JUnit 5, Mockito, Testcontainers, TDD, contract testing.

| Semana | Días | Carpeta |
|--------|------|---------|
| S13-S16 | Testing unitario → integración → contratos | D61-D80 | `07-testing/` |

**Proyecto:** Suite completa sobre API Spring (preparación Fase 6)

---

## Mes 5 — Spring Framework Core

**Objetivo mensual:** IoC, DI, beans, lifecycle; API modular sin Boot.

| Semana | Días | Carpeta |
|--------|------|---------|
| S17-S20 | IoC, DI, configuración Java/XML, eventos | D81-D100 | `08-spring-core/` |

**Comparación continua:** NestJS Modules, Providers, `@Injectable()`

---

## Mes 6 — Spring Boot

**Objetivo mensual:** REST profesional, validation, exception handling, profiles.

| Semana | Días | Carpeta |
|--------|------|---------|
| S21-S24 | Starters, REST, DTOs, OpenAPI | D101-D120 | `09-spring-boot/` |

**Proyecto portafolio 2:** CRUD Spring Boot

---

## Mes 7 — Persistencia

**Objetivo mensual:** JPA, Hibernate, transacciones, specifications.

| Semana | Días | Carpeta |
|--------|------|---------|
| S25-S28 | Entidades, relaciones, queries, N+1 | D121-D140 | `10-persistencia/` |

**Proyecto:** Sistema de órdenes

---

## Mes 8 — Seguridad

**Objetivo mensual:** Spring Security, JWT, OAuth2/OIDC.

| Semana | Días | Carpeta |
|--------|------|---------|
| S29-S32 | AuthN, AuthZ, JWT, OAuth2 | D141-D160 | `11-seguridad/` |

**Proyecto portafolio 4:** Plataforma autenticación

---

## Mes 9 — Arquitectura empresarial

**Objetivo mensual:** Hexagonal, DDD, CQRS, EDA en Spring.

| Semana | Días | Carpeta |
|--------|------|---------|
| S33-S36 | Capas, agregados, commands/queries | D161-D180 | `12-arquitectura/` |

**Proyecto portafolio 6:** CQRS + DDD

---

## Mes 10 — Microservicios

**Objetivo mensual:** Spring Cloud, gateway, resilience, config.

| Semana | Días | Carpeta |
|--------|------|---------|
| S37-S40 | Eureka, Feign, Gateway, Resilience4j | D181-D200 | `13-microservicios/` |

**Proyecto portafolio 5:** Ecosistema microservicios

---

## Mes 11 — Cloud Native + Kubernetes

**Objetivo mensual:** Docker, Helm, AWS, despliegue K8s.

| Semana | Días | Carpeta |
|--------|------|---------|
| S41-S44 | Containers, K8s, observabilidad base | D201-D220 | `14-cloud-native/`, `15-kubernetes/` |

**Proyecto portafolio 7-8:** Distribuido + Multi-tenant

---

## Mes 12 — Nivel Senior + Enterprise Final

**Objetivo mensual:** Performance, virtual threads, system design, proyecto final.

| Semana | Días | Carpeta |
|--------|------|---------|
| S45-S48 | JVM tuning, OTel, entrevistas, proyecto final | D221-D240 | `16-performance/`, `17-system-design/` |

**Proyecto portafolio 9:** [Enterprise Final](../19-portfolio-projects/proyecto-09-enterprise-final.md)

---

## Convención de archivos diarios

```
{modulo}/semana-{NN}/dia-{NN}.md
```

Ejemplo: `01-java-fundamentals/semana-01/dia-01.md`

Cada archivo incluye tiempos: **60 / 90 / 120 min**.

---

## Ritmo recomendado por perfil

| Perfil | Días/semana | Finalización |
|--------|-------------|--------------|
| Tiempo completo | 5 | 12 meses |
| Medio tiempo | 3 | ~20 meses |
| Intensivo | 6-7 | ~9 meses |

---

## Certificaciones (paralelo desde mes 6)

- **OCP Java:** repaso semanal `22-certification/ocp-java/`
- **Spring Professional:** desde mes 8 `22-certification/spring-professional/`

---

## Próximo paso

Abre: **[01-java-fundamentals/semana-01/dia-01.md](../01-java-fundamentals/semana-01/dia-01.md)**
