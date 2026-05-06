#  RabbitMQ Laboratory — Asynchronous Microservices Communication

Solución al laboratorio de **Ingeniería de Sistemas 2026-I** sobre comunicación asíncrona entre microservicios utilizando **RabbitMQ** como message broker y **Python** como lenguaje de implementación.

---

##  Descripción del Proyecto

Este proyecto simula la comunicación asíncrona entre dos microservicios independientes a través de RabbitMQ:

| Componente | Archivo | Rol |
|------------|---------|-----|
| **Publisher** | `publisher.py` | Microservicio que genera y publica eventos de pago (`PaymentCreated`) hacia RabbitMQ. |
| **Consumer** | `consumer.py` | Microservicio que escucha la cola, procesa cada evento recibido, lo imprime en consola y confirma su procesamiento (acknowledge). |
| **Broker** | RabbitMQ (Docker) | Infraestructura de mensajería que recibe, enruta y almacena los mensajes entre publisher y consumer. |

### Flujo de comunicación

```
Publisher (publisher.py)
        │
        │  publica evento JSON
        ▼
  Exchange: microservices.events  (tipo: direct)
        │
        │  routing_key: payment.created
        ▼
  Queue: payment.created.queue
        │
        │  consume y hace acknowledge
        ▼
Consumer (consumer.py)
```

### Estructura del mensaje

Cada mensaje publicado sigue este formato JSON:

```json
{
  "eventType": "PaymentCreated",
  "id": "PAY-001",
  "amount": 160000,
  "status": "APPROVED",
  "createdAt": "2026-05-06T16:00:00.000000"
}
```

| Campo | Descripción |
|-------|-------------|
| `eventType` | Tipo de evento de negocio |
| `id` | Identificador único del pago |
| `amount` | Monto del pago en pesos |
| `status` | Estado de la transacción |
| `createdAt` | Fecha y hora de creación (ISO 8601) |

---

##  Requisitos Previos

- **Docker Desktop** instalado y en ejecución ([descargar aquí](https://www.docker.com/products/docker-desktop/))
- **Python 3.8+** ([descargar aquí](https://www.python.org/downloads/))
- **pip** (incluido con Python)
- Conexión a internet (para descargar la imagen de RabbitMQ la primera vez)

---

##  Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone <tu-enlace-de-github>
cd rabbitmq-lab
```

### 2. Crear y activar un entorno virtual (recomendado)

```bash
# Crear el entorno virtual
python -m venv venv

# Activar (Windows - PowerShell)
.\venv\Scripts\Activate.ps1

# Activar (Windows - CMD)
.\venv\Scripts\activate.bat

# Activar (Linux/Mac)
source venv/bin/activate
```

### 3. Instalar dependencias de Python

```bash
pip install -r requirements.txt
```

> La única dependencia es **pika** (`pika==1.3.2`), el cliente oficial de RabbitMQ para Python.

### 4. Levantar RabbitMQ con Docker

```bash
docker run -d --hostname rabbit-host --name rabbitmq-lab ^
  -p 5672:5672 ^
  -p 15672:15672 ^
  rabbitmq:4-management
```

> **Nota:** Si usas Git Bash o terminal Linux, reemplaza `^` por `\`.

| Puerto | Uso |
|--------|-----|
| `5672` | Protocolo AMQP (conexión de las aplicaciones) |
| `15672` | Management UI (panel web de administración) |

### 5. Verificar que RabbitMQ está corriendo

```bash
docker ps
```

Deberías ver el contenedor `rabbitmq-lab` con estado `Up`.

También puedes acceder al panel de administración web:

- **URL:** [http://localhost:15672](http://localhost:15672)
- **Usuario:** `guest`
- **Contraseña:** `guest`

---

##  Ejecución

> **Importante:** Asegúrate de que el contenedor de RabbitMQ esté corriendo antes de ejecutar las aplicaciones.

### Paso 1 — Ejecutar el Consumer (en una terminal)

```bash
python consumer.py
```

El consumer quedará en espera de mensajes:

```
 [*] Esperando mensajes. Para salir presiona CTRL+C
```

### Paso 2 — Ejecutar el Publisher (en otra terminal)

```bash
python publisher.py
```

El publisher enviará 5 mensajes con un intervalo de 1 segundo entre cada uno:

```
[*] Iniciando la publicación de 5 mensajes...
 [x] Enviado evento para pago: PAY-001
 [x] Enviado evento para pago: PAY-002
 [x] Enviado evento para pago: PAY-003
 [x] Enviado evento para pago: PAY-004
 [x] Enviado evento para pago: PAY-005
[*] Proceso de publicación finalizado.
```

### Paso 3 — Observar la salida del Consumer

En la terminal del consumer verás los mensajes procesados en tiempo real:

```
[v] Evento recibido: PAY-001
{
  "eventType": "PaymentCreated",
  "id": "PAY-001",
  "amount": 160000,
  "status": "APPROVED",
  "createdAt": "2026-05-06T16:00:01.123456"
}
```

Para detener el consumer presiona `CTRL+C`.

---

##  Comandos útiles de Docker

| Acción | Comando |
|--------|---------|
| Ver contenedores activos | `docker ps` |
| Ver todos los contenedores | `docker ps -a` |
| Iniciar el contenedor | `docker start rabbitmq-lab` |
| Detener el contenedor | `docker stop rabbitmq-lab` |
| Ver logs del contenedor | `docker logs rabbitmq-lab` |
| Eliminar el contenedor | `docker rm rabbitmq-lab` |

---

##  Estructura del Proyecto

```
rabbitmq-lab/
├── publisher.py        # Microservicio productor — publica 5 eventos a RabbitMQ
├── consumer.py         # Microservicio consumidor — lee, imprime y confirma eventos
├── requirements.txt    # Dependencias de Python (pika)
├── .gitignore          # Archivos excluidos del control de versiones
└── README.md           # Documentación del proyecto
```

---

##  Configuración de RabbitMQ utilizada

| Elemento | Valor |
|----------|-------|
| Virtual Host | `/` |
| Exchange | `microservices.events` |
| Tipo de Exchange | `direct` |
| Queue | `payment.created.queue` |
| Routing Key | `payment.created` |
| Durable | `true` |


##  Tecnologías

- **Python 3** — Lenguaje de implementación
- **pika 1.3.2** — Cliente AMQP para RabbitMQ
- **RabbitMQ 4 (Management)** — Message broker
- **Docker** — Contenedor para RabbitMQ