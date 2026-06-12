# Proyecto Biblioteca — Especificación

> Proyecto integrador Mes 1 · Fase 1

## Arquitectura

```mermaid
flowchart TB
    subgraph interfaces
        CLI[Consola / Scanner]
    end
    subgraph application
        UC1[LoanBookUseCase]
        UC2[ReturnBookUseCase]
        UC3[SearchCatalogUseCase]
    end
    subgraph domain
        Book[Book]
        User[User]
        Loan[Loan]
        REPO[Ports: BookRepository, LoanRepository]
    end
    subgraph infrastructure
        MEM[InMemoryRepositories]
    end
    CLI --> UC1 & UC2 & UC3
    UC1 & UC2 & UC3 --> domain
    MEM -.implements.-> REPO
    UC1 & UC2 --> REPO
```

## Roadmap del proyecto

| Semana | Entrega |
|--------|---------|
| S3 | Entidades Book, User + tests manuales |
| S4 | Loan, reglas, interfaces repository |
| S4 fin | Menú consola + README + lab completo |

## Historias de usuario

1. **Como** bibliotecario **quiero** registrar un libro **para** catalogarlo.
2. **Como** bibliotecario **quiero** prestar a usuario válido **para** tracking.
3. **Como** bibliotecario **quiero** devolver préstamo **para** liberar copia.
4. **Como** usuario **quiero** buscar por autor **para** encontrar material.

## Casos de uso

| ID | Nombre | Actor | Precondición | Postcondición |
|----|--------|-------|--------------|---------------|
| UC-01 | Prestar libro | Bibliotecario | Copias > 0, user bajo límite | Loan activo creado |
| UC-02 | Devolver libro | Bibliotecario | Loan activo existe | Loan cerrado, copia++ |

## Definición técnica

- **Lenguaje:** Java 21
- **Build:** Maven (`mvn package`)
- **Estructura:** hexagonal lite (ver lab)
- **Evolution:** Mes 6 migra a Spring Boot REST (Proyecto 2)

Ver [lab-biblioteca-consola.md](../laboratorios/lab-biblioteca-consola.md).
