# 🚀 Runbook: Ejecución del Framework AI-DLC con Claude + Cursor

---

## Actividad 0: Re-enfoquemos el framework

> ¿Cómo podemos retomar el framework para avanzar a nuestro ritmo? …

> **💬 PROMPT / CONTEXTO**
>
> Confírmame en qué fase de AI-DLC nos encontramos, para avanzar.

---

## Paso 1: Cocreación con AI-DLC Framework | Construction

> 🎯 **Objetivo:** Transformar las especificaciones en código funcional y probado a través de etapas disciplinadas.

### 📁 Actividades de la fase Construction

A continuación se describen las fases que se trabajan durante la fase Construction del ciclo de vida de desarrollo impulsado por IA (AI-DLC).

| Actividad | Descripción |
| :--- | :--- |
| **Modelo de dominio** | Modelar la lógica de negocio a nivel táctico, usando DDD. |
| **Análisis ADR** | Documentar decisiones arquitectónicas significativas. |
| **Diseño técnico** | Basado en el modelo de dominio y las decisiones arquitectónicas. |
| **Implementar** | Generar código de producción. |
| **Prueba** | Verificar la corrección del código mediante pruebas. |

A continuación se detallan las actividades, el proceso de desarrollo de cada una y un ejemplo como muestra de los artefactos generados durante la cocreación a partir del framework para el producto guía de curso **EntreVista AI** (plataforma de entrevistas agénticas que conduce screenings conversacionales inteligentes).

---

# 🏗️ Generación de Unidades: Unidad 1 (U1)

---

### ☐ `U1` — Functional Design

| Artefacto | Descripción |
| :--- | :--- |
| 📄 `domain-entities.md` | Contextos delimitados, Entidades y Value Objects. |
| 📄 `business-rules.md` | Pasos y comportamientos de lógica de negocio. |
| 📄 `business-logic-model.md` | Modelo integrado de reglas y entidades. |

---

### ☐ `U1` — NFR Requirements

- 📈 Escalabilidad
- ⚡ Performance
- 🛡️ Seguridad
- 🛠️ Mantenibilidad
- 🗳️ Disponibilidad

> Las decisiones aquí tomadas alimentan el **Registro de Decisiones de Arquitectura (ADR)**.

---

### ☐ `U1` — NFR Design (ADR Analysis)

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {
  'primaryColor': '#ffffff',
  'primaryTextColor': '#1a1a2e',
  'lineColor': '#64748b',
  'fontFamily': 'inter, sans-serif'
}}}%%
graph LR
    P1["1️⃣ Pregunta (Cómo)"]
    P2["2️⃣ Requerimiento No Funcional"]
    P3["3️⃣ Diseño de requerimiento no funcional"]

    P1 --> P2 --> P3

    style P1 fill:#f0fdf4,stroke:#16a34a,stroke-width:2px,color:#14532d
    style P2 fill:#f0fdf4,stroke:#16a34a,stroke-width:2px,color:#14532d
    style P3 fill:#f0fdf4,stroke:#16a34a,stroke-width:2px,color:#14532d
```


#### 🗳️ Decisión de Disponibilidad

**Q6: ¿Qué nivel de disponibilidad se requiere para el MVP?**

> **Selección:** `A) 99.5% mensual` (~3.6h downtime/mes). Balance óptimo costo/estabilidad para MVP.

**🎯 Target: NFR-U1-03 (Disponibilidad)**
Métrica objetivo: **99.5%**. Implementación de modos degradados para resiliencia.

#### 🏗️ Patrón 1: Degraded Mode (Redis → PostgreSQL Fallback)

- **Problema:** El fallo de Redis bloquea `SessionStore`, interrumpiendo al candidato.
- **Solución:** Bloque `Try/Except` con fallback transparente a PostgreSQL para persistencia de sesión.
- **Impacto:** Garantiza el cumplimiento de **NFR-U1-03** ante fallos de infraestructura de caché.

---

### ☐ `U1` — Infrastructure Design

```
// Ready for Deployment
[✓] Módulos de infraestructura definidos
[✓] Recursos de nube/on-premise listos para implementar
```

**Ejemplo diagrama de Despliegue Mermaid**

```mermaid
flowchart TB
    Browser["Dashboard Browser\nHTTPS · TLS 1.3"]
    Consumers["Consumer Lambdas\nconversation · evaluation\ncampaign · compliance"]

    subgraph AWS["AWS Cloud — us-east-1"]

        subgraph APIGW_Box["API Gateway HTTP API — entrevista-auth-api"]
            APIGW["Route Throttling\n/auth/login: 5 req/min/IP\n/auth/refresh, /logout: 30 req/min/IP\n/auth/jwks: 100 req/min/IP"]
        end

        subgraph VPC["entrevista-vpc — Private Subnets (us-east-1a · us-east-1b)"]

            subgraph LambdaFn["Lambda — entrevista-auth\nPython 3.12 · arm64 · 512 MB · 30s timeout"]
                Mangum["Mangum ASGI Adapter\n(Lambda event bridge)"]
                FastAPI["FastAPI App + AuthRouter"]
                AuthSvc["AuthService\n(login · refresh · logout · change-password · bootstrap)"]
                TokenMgr["TokenManager\n(RS256 sign/verify · JWKS · revocation)"]
                BFP["BruteForceProtector\n(5 attempts / 15 min lockout)"]
                OpMgr["OperatorManager\n(create · get · update · deactivate)"]
                AuditLog["Audit Logger\nJSON structured events → stdout"]
            end

            VPCEp["VPC Endpoint\ncom.amazonaws.secretsmanager\n(private — no NAT)"]

        end

        subgraph SM["AWS Secrets Manager"]
            SKPriv["entrevista/auth/rs256-private-key\n(PEM RSA-4096)"]
            SKPub["entrevista/auth/rs256-public-key\n(PEM RSA-4096)"]
            SKBoot["entrevista/auth/bootstrap-secret\n(hex-64)"]
            SKMongo["entrevista/mongodb-uri\n(Atlas connection string)"]
        end

        subgraph CWL["CloudWatch Logs"]
            LG1["/aws/lambda/entrevista-auth\n90-day retention"]
            LG2["/aws/apigateway/entrevista-auth\n30-day retention"]
            Alarms["Alarms\nErrors > 5/5min\nThrottles > 0/5min\n5XX Login > 3/5min"]
        end

        IAMRole["IAM Role: entrevista-auth-lambda-role\nGetSecretValue on entrevista/auth/*\nVPC Execution + CloudWatch Logs"]

    end

    subgraph Atlas["MongoDB Atlas — VPC Peered"]
        MongoOp["operators\n(tenant_id+email unique idx)"]
        MongoRT["refresh_tokens\n(TTL index on expires_at)"]
        MongoRev["revoked_tokens\n(TTL index on expires_at)"]
    end

    %% External connections
    Browser     -->|"HTTPS · TLS 1.3"| APIGW_Box
    Consumers   -->|"GET /auth/jwks\ncold start only"| APIGW_Box

    %% API GW → Lambda
    APIGW_Box   -->|"Lambda Proxy Invoke\nsynchronous"| LambdaFn

    %% Lambda cold start → Secrets (via VPC endpoint)
    LambdaFn    -->|"Cold start\nload 4 secrets\ncached per instance"| VPCEp
    VPCEp       --> SM

    %% Lambda → MongoDB (VPC peering)
    LambdaFn    -->|"motor driver · TCP 27017\nVPC Peering · TLS 1.2+\nmaxPoolSize=1"| Atlas

    %% Logging
    AuditLog    -->|"stdout captured\nby Lambda runtime"| LG1
    APIGW_Box   -->|"access logs"| LG2
    LG1         --- Alarms
    LG2         --- Alarms

    %% IAM
    IAMRole     -.->|"execution role"| LambdaFn

    %% Styles
    style AWS fill:#F0F7FF,stroke:#2D6EBF,stroke-width:2px
    style VPC fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px
    style LambdaFn fill:#FFFDE7,stroke:#F57F17,stroke-width:2px
    style Atlas fill:#FFF3E0,stroke:#E65100,stroke-width:2px
    style SM fill:#FCE4EC,stroke:#880E4F,stroke-width:2px
    style CWL fill:#EDE7F6,stroke:#4527A0,stroke-width:2px
    style APIGW_Box fill:#E3F2FD,stroke:#1565C0,stroke-width:2px
    style IAMRole fill:#EFEBE9,stroke:#4E342E,stroke-width:1px,stroke-dasharray:5 5
    style Browser fill:#E8EAF6,stroke:#283593,stroke-width:2px
    style Consumers fill:#E8EAF6,stroke:#283593,stroke-width:2px
```

---

### ☐ `U1` — Code Generation

> Generación automática de artefactos de código basada en las definiciones funcionales, NFR y de infraestructura previamente validadas.
> Generar código de producción:
> * Seguir los estándares de codificación
> * Aplicar patrones de diseño
> * Escribir código limpio y fácil de mantener

.
├── Makefile
├── pyproject.toml
├── README.md
├── scripts
│   └── create_indexes.py
├── src
│   ├── __init__.py
│   ├── app.py
│   ├── audit_logger.py
│   ├── auth_service.py
│   ├── brute_force.py
│   ├── config.py
│   ├── db
│   │   ├── __init__.py
│   │   └── mongo.py
│   ├── handler.py
│   ├── middleware
│   │   ├── __init__.py
│   │   └── auth.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── operator.py
│   │   └── token.py
│   ├── operator_manager.py
│   ├── router.py
│   ├── schemas
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── operator.py
│   ├── secrets.py
│   └── token_manager.py
└── tests
    ├── __init__.py
    ├── conftest.py
    ├── integration
    │   ├── __init__.py
    │   ├── test_auth_endpoints.py
    │   └── test_operator_endpoints.py
    └── unit
        ├── __init__.py
        ├── test_auth_service.py
        ├── test_brute_force.py
        └── test_operator_manager.py

---

### ☐ `U1` — Test

> Generación automática de artefactos con pruebas unitarias y de integración, asociadas a cada uno de los criterios de aceptación descritos en los escenarios de las historias de usuario.
> Pruebas: 
>Verificar la corrección:
> * Pruebas unitarias para la lógica del dominio
> * Pruebas de integración para interfaces
>* Pruebas de aceptación para historias

.
├── __init__.py
├── conftest.py
├── integration
│   ├── __init__.py
│   ├── test_auth_endpoints.py
│   └── test_operator_endpoints.py
└── unit
    ├── __init__.py
    ├── test_auth_service.py
    ├── test_brute_force.py
    └── test_operator_manager.py

---