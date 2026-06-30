# Event Ledger - Project Structure & Files

## Project Layout
```
event-ledger/
├── pom.xml                                  (Root Maven POM)
├── docker-compose.yml                       (Docker Compose configuration)
├── README.md                                (Documentation)
│
├── gateway/                                 (Event Gateway Service - Port 8080)
│   ├── pom.xml                             (Gateway Maven config)
│   ├── Dockerfile                          (Gateway Docker image)
│   └── src/
│       ├── main/
│       │   ├── java/com/eventledger/gateway/
│       │   │   ├── domain/
│       │   │   │   ├── Event.java          (JPA Entity)
│       │   │   │   ├── EventRepository.java (Spring Data Repository)
│       │   │   │   ├── EventRequest.java   (Request DTO)
│       │   │   │   └── ErrorResponse.java  (Error Response DTO)
│       │   │   ├── service/
│       │   │   │   ├── EventService.java   (Business Logic)
│       │   │   │   └── AccountServiceClient.java (Circuit Breaker Client)
│       │   │   ├── controller/
│       │   │   │   └── EventController.java (REST Endpoints)
│       │   │   └── GatewayApplication.java (Spring Boot Entry Point)
│       │   └── resources/
│       │       └── application.yml          (Gateway Configuration)
│       └── test/
│           └── java/com/eventledger/gateway/
│               ├── EventControllerTest.java
│               ├── EventServiceTest.java
│               ├── EventServiceIntegrationTest.java
│               └── ResiliencyTest.java
│
├── account-service/                        (Account Service - Port 8081)
│   ├── pom.xml                            (Account Service Maven config)
│   ├── Dockerfile                         (Account Service Docker image)
│   └── src/
│       ├── main/
│       │   ├── java/com/eventledger/account/
│       │   │   ├── domain/
│       │   │   │   ├── Transaction.java     (JPA Entity)
│       │   │   │   ├── TransactionRepository.java (Spring Data Repository)
│       │   │   │   ├── BalanceResponse.java (Balance DTO)
│       │   │   │   └── TransactionRequest.java (Request DTO)
│       │   │   ├── service/
│       │   │   │   └── AccountService.java (Business Logic)
│       │   │   ├── controller/
│       │   │   │   └── AccountController.java (REST Endpoints)
│       │   │   └── AccountServiceApplication.java (Spring Boot Entry Point)
│       │   └── resources/
│       │       └── application.yml         (Account Service Configuration)
│       └── test/
│           └── java/com/eventledger/account/
│               ├── AccountControllerTest.java
│               ├── AccountServiceTest.java
│               └── AccountServiceIntegrationTest.java
```

## File Descriptions

### Gateway Service (Port 8080)

#### Domain Layer (gateway/src/main/java/com/eventledger/gateway/domain/)
- **Event.java**: JPA entity representing an event record stored locally at the gateway
- **EventRepository.java**: Spring Data JPA repository for event persistence
- **EventRequest.java**: DTO for incoming event submissions from clients
- **ErrorResponse.java**: Standardized error response object

#### Service Layer (gateway/src/main/java/com/eventledger/gateway/service/)
- **EventService.java**: 
  - Validates incoming events
  - Ensures idempotency (duplicate prevention)
  - Stores events locally
  - Calls Account Service via REST
  - Integrates trace ID propagation
  
- **AccountServiceClient.java**:
  - Makes HTTP calls to Account Service
  - Implements Circuit Breaker pattern (Resilience4j)
  - Implements Retry logic
  - Propagates X-Trace-ID header
  - Handles service unavailability gracefully

#### Controller Layer (gateway/src/main/java/com/eventledger/gateway/controller/)
- **EventController.java**:
  - `POST /events` - Submit transaction events
  - `GET /events/{id}` - Retrieve single event
  - `GET /events?account={accountId}` - List events by account (sorted by timestamp)
  - `GET /health` - Health check endpoint
  - Generates trace IDs for each request

#### Application Entry Point
- **GatewayApplication.java**: Spring Boot main application, configures RestTemplate bean

#### Configuration
- **application.yml**: 
  - H2 in-memory database configuration
  - Resilience4j circuit breaker settings
  - Retry configuration
  - Logging settings
  - Account Service URL

### Account Service (Port 8081)

#### Domain Layer (account-service/src/main/java/com/eventledger/account/domain/)
- **Transaction.java**: JPA entity representing a transaction applied to an account
- **TransactionRepository.java**: Spring Data JPA repository for transaction persistence
- **BalanceResponse.java**: DTO for balance query responses
- **TransactionRequest.java**: DTO for incoming transaction requests

#### Service Layer (account-service/src/main/java/com/eventledger/account/service/)
- **AccountService.java**:
  - Applies transactions to accounts (with idempotency check)
  - Calculates current balance from transaction history
  - Handles out-of-order events (sorts by eventTimestamp)
  - Manages MDC (Mapped Diagnostic Context) for tracing
  - Retrieves transaction history for accounts

#### Controller Layer (account-service/src/main/java/com/eventledger/account/controller/)
- **AccountController.java**:
  - `POST /accounts/{accountId}/transactions` - Apply transaction to account
  - `GET /accounts/{accountId}/balance` - Get current account balance
  - `GET /accounts/{accountId}` - Get full account details with transaction history
  - `GET /health` - Health check endpoint
  - Receives trace ID in X-Trace-ID header

#### Application Entry Point
- **AccountServiceApplication.java**: Spring Boot main application

#### Configuration
- **application.yml**:
  - H2 in-memory database configuration
  - Logging settings
  - Managed Endpoints (health check)

### Test Files

#### Gateway Tests
- **EventControllerTest.java**: REST API endpoint tests using MockMvc
- **EventServiceTest.java**: Business logic validation tests
- **EventServiceIntegrationTest.java**: Full integration tests with database
- **ResiliencyTest.java**: Validation and error handling tests

#### Account Service Tests
- **AccountControllerTest.java**: REST API endpoint tests
- **AccountServiceTest.java**: Business logic tests (balance calculation, idempotency)
- **AccountServiceIntegrationTest.java**: Full integration tests with database

### Configuration Files

#### Root Configuration
- **pom.xml**: Maven parent POM with dependency management, Spring Boot configuration
- **docker-compose.yml**: Docker Compose file for running both services
- **README.md**: Complete project documentation

#### Module Configuration
- **gateway/pom.xml**: Gateway module dependencies
- **gateway/Dockerfile**: Multi-stage Docker build for gateway
- **gateway/src/main/resources/application.yml**: Gateway application properties
- **account-service/pom.xml**: Account Service module dependencies
- **account-service/Dockerfile**: Multi-stage Docker build for Account Service
- **account-service/src/main/resources/application.yml**: Account Service properties

## Key Features Implemented

### 1. Idempotency ✓
- Events with duplicate eventId are detected and rejected with HTTP 409
- Transactions are only applied once per eventId

### 2. Out-of-Order Tolerance ✓
- Events stored by arrival sequence
- Event listings returned sorted by eventTimestamp
- Balance calculations correct regardless of arrival order

### 3. Distributed Tracing ✓
- Gateway generates UUID trace ID per request
- Propagated to Account Service via X-Trace-ID header
- Logged in both services via MDC (Mapped Diagnostic Context)

### 4. Resilience ✓
- Circuit Breaker: Stops calling Account Service after 5 consecutive failures
- Retry: Attempts 3 times with 1s wait between retries
- Graceful fallback: Returns 503 Service Unavailable

### 5. Graceful Degradation ✓
- Read operations work when Account Service is down
- Write operations return clear error messages
- Health checks independent per service

### 6. Validation ✓
- All required fields validated
- Amount must be > 0
- Type must be CREDIT or DEBIT
- ISO 8601 timestamp validation

## How to Build & Deploy

### Build
```bash
mvn clean install
```

### Run Locally
```bash
# Terminal 1: Account Service
cd account-service && mvn spring-boot:run

# Terminal 2: Gateway
cd gateway && mvn spring-boot:run
```

### Run with Docker
```bash
docker-compose up --build
```

### Run Tests
```bash
mvn test
mvn test -Dtest=EventControllerTest
mvn test -Dtest=AccountServiceIntegrationTest
```

## Trace Propagation Flow

1. Client sends request to Gateway
2. Gateway generates trace ID: `UUID.randomUUID()`
3. Event stored locally with trace ID in MDC
4. Gateway calls Account Service with `X-Trace-ID` header
5. Account Service receives trace ID and adds to MDC
6. Both services log trace ID with every log message
7. Logs can be correlated across services using trace ID

## Circuit Breaker States

### CLOSED (Normal)
- Calls to Account Service proceed normally
- Failures are counted

### OPEN (After 5 failures)
- Calls immediately fail without contacting Account Service
- Gateway returns 503 Service Unavailable to clients
- Wait time: 30 seconds

### HALF_OPEN
- After wait duration, allows 2 probe requests
- If successful: transitions to CLOSED
- If fail: transitions back to OPEN

