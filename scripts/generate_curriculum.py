#!/usr/bin/env python3
"""
Generador de contenido diario — Academia Java + Spring Boot.
Ejecutar desde la raíz de java-spring-academy:
  python scripts/generate_curriculum.py
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Day:
    global_day: int
    module: str
    week: int
    week_day: int
    title: str
    objective: str
    theory: List[str]
    nestjs: List[str]
    typescript: List[str]
    basic_example: str
    intermediate_example: str
    advanced_example: str
    practices: List[str]
    antipatterns: List[str]
    mistakes: List[str]
    guided_exercise: str
    lab: str
    challenge: str
    resources: List[str]
    checklist: List[str]
    monthly_objective: str = ""
    weekly_objective: str = ""


def week_objectives() -> dict[int, str]:
    return {
        1: "Configurar entorno profesional Java y dominar tipos primitivos, referencias y operadores.",
        2: "Control de flujo, métodos, arrays y strings con estilo Java idiomático.",
        3: "Modelar dominio con clases, encapsulamiento y composición.",
        4: "Herencia, interfaces, polimorfismo y abstracción aplicados al dominio.",
        5: "Collections Framework: List, Set, Map y complejidad algorítmica.",
        6: "Streams API, lambdas y programación funcional en Java.",
        7: "Generics, enums, records y type safety en APIs.",
        8: "Excepciones checked/unchecked y metadata con annotations.",
        9: "Arquitectura JVM: heap, stack, metaspace y ciclo de vida de objetos.",
        10: "Garbage Collector, tuning básico y herramientas de diagnóstico.",
        11: "Memory leaks, JFR, VisualVM y optimización guiada.",
        12: "Threads, executors y virtual threads (Project Loom).",
        13: "JUnit 5, assertions y estructura de tests unitarios.",
        14: "Mockito, test doubles y diseño testeable.",
        15: "Testcontainers e integration testing contra infra real.",
        16: "TDD, contract testing y pirámide de testing.",
        17: "IoC, ApplicationContext y comparación con NestJS DI.",
        18: "Beans, scopes, lifecycle y configuración @Configuration.",
        19: "Spring events, profiles y modularización.",
        20: "Consolidación Spring Core — API modular sin Boot.",
        21: "Spring Boot starters, auto-config y convención sobre configuración.",
        22: "REST controllers, DTOs, validation y Problem Details.",
        23: "Exception handling global, logging estructurado y OpenAPI.",
        24: "Profiles, externalized config y Actuator.",
        25: "JPA entities, mappings y EntityManager.",
        26: "Relaciones JPA, fetch types y N+1.",
        27: "Transactions, isolation y Spring Data JPA.",
        28: "Specifications, queries nativas y performance persistencia.",
        29: "Spring Security fundamentals y filter chain.",
        30: "JWT, sessionless auth y password encoding.",
        31: "OAuth2, OIDC y integración con IdP.",
        32: "Autorización roles/permisos y method security.",
        33: "Clean/Hexagonal architecture en Spring.",
        34: "DDD: agregados, VOs, domain events.",
        35: "CQRS: commands, queries, handlers.",
        36: "Event-driven architecture y outbox pattern.",
        37: "Service discovery, Eureka y client-side load balancing.",
        38: "OpenFeign, REST clients y resilience.",
        39: "API Gateway, config server y centralización.",
        40: "Circuit breaker, bulkhead y chaos básico.",
        41: "Docker multi-stage para Spring Boot.",
        42: "AWS: ECS/EKS, RDS, secrets y IAM.",
        43: "Kubernetes deployments, services, ingress.",
        44: "Helm charts y GitOps intro.",
        45: "JVM performance tuning y profiling avanzado.",
        46: "Thread pools, backpressure y alto tráfico.",
        47: "OpenTelemetry, métricas y tracing distribuido.",
        48: "System design y proyecto enterprise final.",
    }


def month_objectives() -> dict[int, str]:
    return {
        1: "Dominar fundamentos Java y POO; entregar proyecto Biblioteca.",
        2: "Java profesional: Collections, Streams, Generics; motor empleados.",
        3: "Comprender JVM y diagnosticar problemas de memoria.",
        4: "Testing enterprise: unit, integration, contract, TDD.",
        5: "Spring Framework Core e inversión de control avanzada.",
        6: "Spring Boot REST production-ready.",
        7: "Persistencia JPA/Hibernate con transacciones correctas.",
        8: "Seguridad Spring: JWT, OAuth2, autorización fina.",
        9: "Arquitectura hexagonal, DDD y CQRS.",
        10: "Microservicios resilientes con Spring Cloud.",
        11: "Cloud native: Docker, K8s, AWS.",
        12: "Performance, observabilidad, system design y portfolio final.",
    }


def build_days() -> List[Day]:
    """Construye 240 días lectivos (48 semanas × 5 días)."""
    topics_by_week = {
        1: [
            ("Bienvenida, roadmap y mentalidad Java enterprise", "Entender el ecosistema Java vs Node/NestJS"),
            ("Instalación JDK 21 LTS y variables de entorno", "Configurar JAVA_HOME, PATH y verificar con java -version"),
            ("IntelliJ IDEA: proyecto, structure, run configurations", "IDE productivo equivalente a VS Code + Nest CLI"),
            ("Maven: POM, ciclo de vida, dependencias", "Comparar con npm/package.json y nx.json"),
            ("Gradle intro y tipos primitivos vs referencias", "int vs Integer, stack vs heap preview"),
        ],
        2: [
            ("Operadores aritméticos, lógicos y precedencia", "Diferencias sutiles vs JavaScript"),
            ("Condicionales if/switch y switch expressions Java 21", "Pattern matching preview"),
            ("Bucles for, while, do-while y enhanced for", "Iteración vs for..of TS"),
            ("Métodos: firma, overload, varargs", "Comparar con functions TS y decorators"),
            ("Arrays unidimensionales y multidimensionales", "Arrays fijos vs listas dinámicas"),
        ],
        3: [
            ("String, StringBuilder e inmutabilidad", "Por qué String no es como string TS"),
            ("Introducción a clases y objetos", "class vs interface TS — semántica distinta"),
            ("Constructores y this", "Constructor vs object literal"),
            ("Encapsulamiento: private, getters/setters", "Por qué no exponer estado mutable"),
            ("Composición vs herencia — cuándo usar cada una", "Prefer composition en enterprise"),
        ],
        4: [
            ("Herencia extends y super", "extends single inheritance"),
            ("Interfaces y default methods", "interface Java vs TS structural typing"),
            ("Polimorfismo y dynamic dispatch", "Runtime type vs compile-time TS"),
            ("Clases abstractas", "Cuándo abstract class vs interface"),
            ("Proyecto integrador POO — diseño Biblioteca", "Consolidar semana 3-4"),
        ],
    }

    # Expand remaining weeks with generated topic titles
    generic_week_topics = {
        w: [
            (f"Tema A semana {w}", f"Objetivo A semana {w}"),
            (f"Tema B semana {w}", f"Objetivo B semana {w}"),
            (f"Tema C semana {w}", f"Objetivo C semana {w}"),
            (f"Tema D semana {w}", f"Objetivo D semana {w}"),
            (f"Tema E semana {w}", f"Objetivo E semana {w}"),
        ]
        for w in range(5, 49)
    }

    # Rich predefined topics for weeks 5-12 (Java professional + JVM)
    rich = {
        5: ["List y ArrayList", "Set y HashSet", "Map y HashMap", "Queue y Deque", "Iterators y equals/hashCode"],
        6: ["Functional interfaces", "Lambda syntax", "Stream pipeline map/filter", "reduce y collect", "Optional profundo"],
        7: ["Generics wildcards", "Bounded type parameters", "Enums con comportamiento", "Records Java 16+", "Sealed classes preview"],
        8: ["Exception hierarchy", "try-catch-finally", "Custom exceptions", "Built-in annotations", "Custom annotations"],
        9: ["JVM overview", "Class loading", "Heap generations", "Stack frames", "Bytecode intro"],
        10: ["GC algorithms G1/ZGC", "GC logs", "Heap dumps", "Metaspace", "Safepoints"],
        11: ["Memory leak patterns", "JFR recording", "VisualVM", "Async profiler intro", "Lab optimización"],
        12: ["Thread basics", "synchronized y locks", "ExecutorService", "CompletableFuture", "Virtual threads"],
    }
    for w, titles in rich.items():
        generic_week_topics[w] = [(t, f"Dominar {t.lower()}") for t in titles]

    module_map: dict[int, str] = {}
    for w in range(1, 49):
        if w <= 3:
            module_map[w] = "01-java-fundamentals"
        elif w == 4:
            module_map[w] = "02-poo"
        elif w == 5:
            module_map[w] = "04-colecciones"
        elif w <= 8:
            module_map[w] = "03-java-avanzado"
        elif w <= 11:
            module_map[w] = "06-jvm"
        elif w == 12:
            module_map[w] = "05-concurrencia"
        elif w <= 16:
            module_map[w] = "07-testing"
        elif w <= 20:
            module_map[w] = "08-spring-core"
        elif w <= 24:
            module_map[w] = "09-spring-boot"
        elif w <= 28:
            module_map[w] = "10-persistencia"
        elif w <= 32:
            module_map[w] = "11-seguridad"
        elif w <= 36:
            module_map[w] = "12-arquitectura"
        elif w <= 40:
            module_map[w] = "13-microservicios"
        elif w <= 42:
            module_map[w] = "14-cloud-native"
        elif w <= 44:
            module_map[w] = "15-kubernetes"
        elif w <= 46:
            module_map[w] = "16-performance"
        else:
            module_map[w] = "17-system-design"

    days: List[Day] = []
    g = 0
    for week in range(1, 49):
        month = (week - 1) // 4 + 1
        topics = topics_by_week.get(week) or generic_week_topics[week]
        if week in rich and week not in topics_by_week:
            topics = [(t, f"Dominar {t.lower()}") for t in rich[week]]

        for wd, (title, obj) in enumerate(topics, 1):
            g += 1
            mod = module_map[week]
            days.append(
                Day(
                    global_day=g,
                    module=mod,
                    week=week,
                    week_day=wd,
                    title=title,
                    objective=obj,
                    theory=[
                        f"**{title}**: concepto central del día con enfoque enterprise.",
                        "Contexto de uso en backends Java/Spring Boot en producción.",
                        "Relación con principios SOLID y diseño mantenible.",
                        "Cuándo aplicarlo vs cuándo evitar sobre-ingeniería.",
                    ],
                    nestjs=[
                        "NestJS resuelve esto con Modules/Providers; en Java usarás packages + Spring más adelante.",
                        "La inversión de dependencias en Nest (@Injectable) anticipa el IoC container de Spring.",
                        "DTOs con class-validator ↔ Bean Validation (JSR 380) en Spring.",
                    ],
                    typescript=[
                        "TypeScript es estático pero compilado a JS; Java compila a bytecode JVM.",
                        "null safety: Optional en Java ↔ strictNullChecks en TS.",
                        "Interfaces TS son estructurales; Java interfaces son nominales.",
                    ],
                    basic_example=f"// Ejemplo básico: {title}\npublic class ExampleDay{g} {{\n  public static void main(String[] args) {{\n    System.out.println(\"Día {g}: {title}\");\n  }}\n}}",
                    intermediate_example=f"// Ejemplo intermedio con tests manuales\n// Aplica el concepto '{title}' en un servicio de dominio simulado.",
                    advanced_example=f"// Ejemplo avanzado enterprise\n// Integra '{title}' con manejo de errores, logging y separación de capas.",
                    practices=[
                        "Nombrar clases/métodos con intención de dominio, no técnicos genéricos.",
                        "Un archivo público por top-level class; package por bounded context.",
                        "Preferir inmutabilidad donde el estado no debe cambiar.",
                        "Documentar decisiones no obvias; el código autoexplicativo para el resto.",
                    ],
                    antipatterns=[
                        "God class que mezcla I/O, reglas de negocio y persistencia.",
                        "Exponer colecciones mutables desde getters.",
                        "Capturar Exception genérica y tragar el stack trace.",
                        "Usar float/double para dinero — usar BigDecimal.",
                    ],
                    mistakes=[
                        "Confundir == con .equals() en objetos.",
                        "Olvidar cerrar recursos (try-with-resources existe por esto).",
                        "Modificar lista mientras iteras con enhanced for.",
                        "Asumir que JavaScript number semantics aplican a int/long.",
                    ],
                    guided_exercise=f"Implementa un mini-ejemplo que demuestre **{title}** en 15-20 líneas. Compila con Maven/Gradle.",
                    lab=f"Continúa el laboratorio del módulo `{mod}` aplicando **{title}** al caso empresarial asignado.",
                    challenge=f"Extiende tu solución: añade un caso borde realista relacionado con **{title}** y documenta el porqué.",
                    resources=[
                        "Oracle Java Tutorials — docs.oracle.com/javase/tutorial/",
                        "Effective Java (Joshua Bloch) — items relevantes al tema",
                        "Baeldung — artículos Spring/Java",
                        "Documentación oficial Spring — spring.io/docs",
                    ],
                    checklist=[
                        "Leí y entendí la teoría",
                        "Ejecuté los tres niveles de ejemplos",
                        "Completé ejercicio guiado",
                        "Avancé laboratorio del módulo",
                        "Anoté comparaciones NestJS/TS",
                        "Actualicé progress-tracker.md",
                    ],
                    monthly_objective=month_objectives().get(month, ""),
                    weekly_objective=week_objectives().get(week, ""),
                )
            )
    return days


def render_day(d: Day) -> str:
    def bullets(items: List[str]) -> str:
        return "\n".join(f"- {i}" for i in items)

    return f"""# Día {d.global_day:02d} — {d.title}

> **Módulo:** `{d.module}` · **Semana {d.week}** · **Día {d.week_day}/5**

## Tiempos de estudio

| Modo | Duración | Alcance |
|------|----------|---------|
| Mínimo | 60 min | Teoría + ejercicio guiado |
| Recomendado | 90 min | + ejemplos intermedios y parte del laboratorio |
| Intensivo | 120 min | + reto adicional y revisión checklist |

## Objetivo

**Diario:** {d.objective}

**Semanal:** {d.weekly_objective}

**Mensual:** {d.monthly_objective}

---

## Introducción

Hoy trabajas **{d.title}**. Como backend senior con background NestJS/TypeScript, ya dominas servicios REST, inyección de dependencias y despliegue cloud — aquí aprendes **cómo Java expresa esas mismas ideas con tipado estático fuerte, JVM y convenciones enterprise**.

Este día conecta teoría con práctica en un escenario que podrías encontrar en un equipo de producto B2B o fintech.

---

## Teoría detallada

{bullets(d.theory)}

### Cómo

Aplica el concepto en código compilable. Verifica con `mvn test` o ejecución desde IntelliJ. Rompe el ejemplo a propósito para ver el error de compilación — en Java, muchos fallos se detectan **antes** de runtime.

### Por qué

En enterprise Java, la mantenibilidad a 3-5 años importa más que la velocidad inicial. El compilador y las convenciones del equipo reducen clases de bugs comunes en runtimes dinámicos.

### Cuándo usarlo

Usa estos patrones cuando el dominio tenga reglas estables, múltiples integraciones y equipo > 3 devs. Evita abstracciones prematuras en scripts o PoCs desechables.

---

## Comparación con NestJS

{bullets(d.nestjs)}

| Concepto | NestJS | Java (hoy / futuro cercano) |
|----------|--------|------------------------------|
| Módulo | `@Module()` | package + (Spring `@Configuration` más adelante) |
| DI | `@Injectable()` | Constructor injection manual → Spring `@Autowired` |
| DTO | class + validators | class + Bean Validation |
| Config | ConfigModule | application.yml + `@ConfigurationProperties` |

---

## Comparación con TypeScript

{bullets(d.typescript)}

---

## Ejemplos básicos

```java
{d.basic_example}
```

---

## Ejemplos intermedios

```java
{d.intermediate_example}
```

---

## Ejemplos avanzados

```java
{d.advanced_example}
```

---

## Buenas prácticas

{bullets(d.practices)}

---

## Anti-patrones

{bullets(d.antipatterns)}

---

## Errores frecuentes

{bullets(d.mistakes)}

---

## Ejercicio guiado

{d.guided_exercise}

**Criterio de éxito:** compila sin warnings críticos y explicas el flujo en voz alta en < 2 min.

---

## Laboratorio

{d.lab}

Ver especificación completa en `{d.module}/laboratorios/` o proyecto del módulo.

---

## Reto adicional

{d.challenge}

---

## Recursos recomendados

{bullets(d.resources)}

---

## Checklist

{bullets([f"[ ] {c}" for c in d.checklist])}

---

**Siguiente:** Día {d.global_day + 1:02d} (si completaste) · **Tracker:** [progress-tracker.md](../../progress-tracker.md)
"""


def write_day(d: Day) -> Path:
    week_folder = f"semana-{d.week:02d}" if d.module.startswith(("01", "02", "03", "04")) else f"semana-{(d.week - 1) % 4 + 1:02d}"
    if d.module in ("06-jvm", "07-testing", "08-spring-core", "09-spring-boot", "10-persistencia",
                    "11-seguridad", "12-arquitectura", "13-microservicios", "14-cloud-native",
                    "15-kubernetes", "16-performance", "17-system-design", "05-concurrencia"):
        week_folder = f"semana-{(d.week - 1) % 4 + 1:02d}"

    out_dir = ROOT / d.module / week_folder
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"dia-{d.global_day:02d}.md"
    path.write_text(render_day(d), encoding="utf-8")
    return path


def write_module_indexes(days: List[Day]) -> None:
    by_module: dict[str, List[Day]] = {}
    for d in days:
        by_module.setdefault(d.module, []).append(d)

    for mod, mod_days in by_module.items():
        lines = [
            f"# {mod}\n",
            f"\n> {len(mod_days)} días asignados en el programa.\n",
            "\n## Índice de días\n",
            "| Día global | Semana | Archivo | Título |",
            "|------------|--------|---------|--------|",
        ]
        for d in mod_days:
            wf = f"semana-{(d.week - 1) % 4 + 1:02d}"
            if mod.startswith(("01", "02")) and d.week <= 4:
                wf = f"semana-{d.week:02d}"
            lines.append(f"| {d.global_day} | S{d.week} | [{wf}/dia-{d.global_day:02d}.md]({wf}/dia-{d.global_day:02d}.md) | {d.title} |")
        (ROOT / mod / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    days = build_days()
    for d in days:
        write_day(d)
    write_module_indexes(days)
    print(f"Generados {len(days)} archivos diarios en {ROOT}")


if __name__ == "__main__":
    main()
