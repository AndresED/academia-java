# Día 03 — IntelliJ IDEA: proyecto, structure, run configurations

> **Módulo:** `01-java-fundamentals` · **Semana 1** · **Día 3/5**

## Tiempos de estudio

| Modo | Duración | Alcance |
|------|----------|---------|
| Mínimo | 60 min | Teoría + ejercicio guiado |
| Recomendado | 90 min | + ejemplos intermedios y parte del laboratorio |
| Intensivo | 120 min | + reto adicional y revisión checklist |

## Objetivo

**Diario:** IDE productivo equivalente a VS Code + Nest CLI

**Semanal:** Configurar entorno profesional Java y dominar tipos primitivos, referencias y operadores.

**Mensual:** Dominar fundamentos Java y POO; entregar proyecto Biblioteca.

---

## Introducción

Hoy trabajas **IntelliJ IDEA: proyecto, structure, run configurations**. Como backend senior con background NestJS/TypeScript, ya dominas servicios REST, inyección de dependencias y despliegue cloud — aquí aprendes **cómo Java expresa esas mismas ideas con tipado estático fuerte, JVM y convenciones enterprise**.

Este día conecta teoría con práctica en un escenario que podrías encontrar en un equipo de producto B2B o fintech.

---

## Teoría detallada

- **IntelliJ IDEA: proyecto, structure, run configurations**: concepto central del día con enfoque enterprise.
- Contexto de uso en backends Java/Spring Boot en producción.
- Relación con principios SOLID y diseño mantenible.
- Cuándo aplicarlo vs cuándo evitar sobre-ingeniería.

### Cómo

Aplica el concepto en código compilable. Verifica con `mvn test` o ejecución desde IntelliJ. Rompe el ejemplo a propósito para ver el error de compilación — en Java, muchos fallos se detectan **antes** de runtime.

### Por qué

En enterprise Java, la mantenibilidad a 3-5 años importa más que la velocidad inicial. El compilador y las convenciones del equipo reducen clases de bugs comunes en runtimes dinámicos.

### Cuándo usarlo

Usa estos patrones cuando el dominio tenga reglas estables, múltiples integraciones y equipo > 3 devs. Evita abstracciones prematuras en scripts o PoCs desechables.

---

## Comparación con NestJS

- NestJS resuelve esto con Modules/Providers; en Java usarás packages + Spring más adelante.
- La inversión de dependencias en Nest (@Injectable) anticipa el IoC container de Spring.
- DTOs con class-validator ↔ Bean Validation (JSR 380) en Spring.

| Concepto | NestJS | Java (hoy / futuro cercano) |
|----------|--------|------------------------------|
| Módulo | `@Module()` | package + (Spring `@Configuration` más adelante) |
| DI | `@Injectable()` | Constructor injection manual → Spring `@Autowired` |
| DTO | class + validators | class + Bean Validation |
| Config | ConfigModule | application.yml + `@ConfigurationProperties` |

---

## Comparación con TypeScript

- TypeScript es estático pero compilado a JS; Java compila a bytecode JVM.
- null safety: Optional en Java ↔ strictNullChecks en TS.
- Interfaces TS son estructurales; Java interfaces son nominales.

---

## Ejemplos básicos

```java
// Ejemplo básico: IntelliJ IDEA: proyecto, structure, run configurations
public class ExampleDay3 {
  public static void main(String[] args) {
    System.out.println("Día 3: IntelliJ IDEA: proyecto, structure, run configurations");
  }
}
```

---

## Ejemplos intermedios

```java
// Ejemplo intermedio con tests manuales
// Aplica el concepto 'IntelliJ IDEA: proyecto, structure, run configurations' en un servicio de dominio simulado.
```

---

## Ejemplos avanzados

```java
// Ejemplo avanzado enterprise
// Integra 'IntelliJ IDEA: proyecto, structure, run configurations' con manejo de errores, logging y separación de capas.
```

---

## Buenas prácticas

- Nombrar clases/métodos con intención de dominio, no técnicos genéricos.
- Un archivo público por top-level class; package por bounded context.
- Preferir inmutabilidad donde el estado no debe cambiar.
- Documentar decisiones no obvias; el código autoexplicativo para el resto.

---

## Anti-patrones

- God class que mezcla I/O, reglas de negocio y persistencia.
- Exponer colecciones mutables desde getters.
- Capturar Exception genérica y tragar el stack trace.
- Usar float/double para dinero — usar BigDecimal.

---

## Errores frecuentes

- Confundir == con .equals() en objetos.
- Olvidar cerrar recursos (try-with-resources existe por esto).
- Modificar lista mientras iteras con enhanced for.
- Asumir que JavaScript number semantics aplican a int/long.

---

## Ejercicio guiado

Implementa un mini-ejemplo que demuestre **IntelliJ IDEA: proyecto, structure, run configurations** en 15-20 líneas. Compila con Maven/Gradle.

**Criterio de éxito:** compila sin warnings críticos y explicas el flujo en voz alta en < 2 min.

---

## Laboratorio

Continúa el laboratorio del módulo `01-java-fundamentals` aplicando **IntelliJ IDEA: proyecto, structure, run configurations** al caso empresarial asignado.

Ver especificación completa en `01-java-fundamentals/laboratorios/` o proyecto del módulo.

---

## Reto adicional

Extiende tu solución: añade un caso borde realista relacionado con **IntelliJ IDEA: proyecto, structure, run configurations** y documenta el porqué.

---

## Recursos recomendados

- Oracle Java Tutorials — docs.oracle.com/javase/tutorial/
- Effective Java (Joshua Bloch) — items relevantes al tema
- Baeldung — artículos Spring/Java
- Documentación oficial Spring — spring.io/docs

---

## Checklist

- [ ] Leí y entendí la teoría
- [ ] Ejecuté los tres niveles de ejemplos
- [ ] Completé ejercicio guiado
- [ ] Avancé laboratorio del módulo
- [ ] Anoté comparaciones NestJS/TS
- [ ] Actualicé progress-tracker.md

---

**Siguiente:** Día 04 (si completaste) · **Tracker:** [progress-tracker.md](../../progress-tracker.md)
