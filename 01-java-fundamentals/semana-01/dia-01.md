# Día 01 — Bienvenida, roadmap y mentalidad Java enterprise

> **Módulo:** `01-java-fundamentals` · **Semana 1** · **Día 1/5**

## Tiempos de estudio

| Modo | Duración | Alcance |
|------|----------|---------|
| Mínimo | 60 min | Introducción + teoría + checklist roadmap |
| Recomendado | 90 min | + comparaciones NestJS/TS + ejercicio guiado |
| Intensivo | 120 min | + leer Effective Java cap. intro + configurar repo Git |

## Objetivo

**Diario:** Entender el ecosistema Java enterprise, tu ruta de 12 meses y cómo transferir tu experiencia NestJS/TypeScript sin arrastrar anti-patrones de Node.

**Semanal:** Configurar entorno profesional Java y dominar tipos primitivos, referencias y operadores.

**Mensual:** Dominar fundamentos Java y POO; entregar proyecto Biblioteca.

---

## Introducción

Bienvenido a una transición **deliberada**, no a un tutorial de "Hola Mundo". Ya sabes construir APIs modulares, desplegar en Kubernetes y diseñar con hexagonal architecture. Java no te pide releer HTTP desde cero — te pide un **nuevo runtime**, un **sistema de tipos nominal** y un **ecosistema maduro** donde compilación, convenciones y operaciones importan tanto como el código.

---

## Teoría detallada

### Qué es Java en 2026 para un backend senior

Java compila a **bytecode** ejecutado por la **JVM**. TypeScript transpila a JavaScript en V8. Implicaciones:

- Errores de tipo detectados **antes** del deploy.
- Ecosistema Spring, Kafka, AWS SDK de grado enterprise.
- JDK **21 LTS** con virtual threads (mes 12).
- Throughput estable y GC tunable bajo carga.

### Stack de ejecución

```
Código Java → javac → bytecode .class → JVM (JIT + GC) → OS/Contenedor
TypeScript  → tsc    → JavaScript     → V8          → OS
```

### Cuándo Java vs Node (decisión honesta)

**Java:** equipos grandes, dominios regulados, integraciones legacy, mantenimiento 5-10 años.

**Node/NestJS:** BFFs ligeros, real-time, equipos full-stack JS homogéneos.

### Mentalidad de transición

| TS/NestJS | Java |
|-----------|------|
| npm install | Maven/Gradle (primera build más lenta) |
| any oculto | Compilador estricto |
| Decorators | Annotations |
| async/await default | Threads / reactive / virtual threads |

---

## Comparación con NestJS

NestJS imita el estilo Spring. Tu mapa mental:

| NestJS | Spring (programa mes 5+) |
|--------|--------------------------|
| `@Module()` | `@Configuration` + scan |
| `@Injectable()` | `@Service` + constructor injection |
| Guards / Pipes | Security filter chain / `@Valid` |
| ConfigModule | `application.yml` |

Si dominas hexagonal en Nest, en Java cambia **syntax y runtime**, no la disciplina.

---

## Comparación con TypeScript

- TS: typing **estructural** en interfaces.
- Java: typing **nominal** (`implements`, `extends`).
- TS: `null` opcional con strictNullChecks.
- Java: `Optional<T>`, anotaciones nullness.

---

## Ejemplos básicos

```java
public class HolaAcademia {
    public static void main(String[] args) {
        System.out.println("Backend senior → Java enterprise");
    }
}
```

---

## Ejemplos intermedios

Estructura de packages alineada a hexagonal:

```
com.empresa.biblioteca.domain
com.empresa.biblioteca.application
com.empresa.biblioteca.infrastructure
com.empresa.biblioteca.interfaces
```

---

## Ejemplos avanzados

Plantilla ADR (Architecture Decision Record):

```markdown
## ADR-001: JDK 21 LTS
Decisión: baseline JDK 21 por LTS y virtual threads.
Alternativa descartada: quedarse solo en Node por requisito corporativo JVM.
```

---

## Buenas prácticas

- Consistencia diaria (60 min > 8 h un domingo).
- Journal de equivalencias TS ↔ Java.
- Repo Git desde el día 1.

---

## Anti-patrones

- Saltarse POO porque "ya programo".
- Estilo Node en Java (globals, callbacks anidados).
- Solo videos sin compilar código.

---

## Errores frecuentes

- Confundir JRE con JDK.
- Múltiples JDK sin `JAVA_HOME`.
- Frustrarse con primera build Maven (descarga deps).

---

## Ejercicio guiado

1. Rellena [progress-tracker.md](../../progress-tracker.md).
2. Lista 5 similitudes NestJS ↔ Spring.
3. Lista 5 diferencias TS ↔ Java.
4. Crea repo Git `java-spring-academy-progress`.

---

## Laboratorio

Lab 0: repo con `labs/`, `notes/`, `portfolio/`. Proyecto Biblioteca en semana 3.

---

## Reto adicional

Borrador LinkedIn: "Por qué un backend NestJS senior aprende Java" — ver [20-content-creation](../../20-content-creation/mes-01/semana-01.md).

---

## Recursos recomendados

- [ROADMAP-MAESTRO.md](../../00-roadmap/ROADMAP-MAESTRO.md)
- *Effective Java* — Joshua Bloch
- spring.io — documentación conceptual

---

## Checklist

- [ ] Roadmap leído
- [ ] Tracker configurado
- [ ] Equivalencias anotadas
- [ ] Repo Git creado
- [ ] Objetivo mes 1 claro

---

**Siguiente:** [dia-02.md](./dia-02.md)
