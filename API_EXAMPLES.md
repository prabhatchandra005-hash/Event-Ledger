# Event Ledger API Examples

## Health Checks

### Gateway Health
```bash
curl http://localhost:8080/health
```

Response:
```json
{"status": "UP", "service": "gateway"}
```

### Account Service Health
```bash
curl http://localhost:8081/health
```

Response:
```json
{"status": "UP", "service": "account-service"}
```

---

## Event Management

### Submit Event (CREDIT)
```bash
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{
    "eventId": "evt-001",
    "accountId": "acct-123",
    "type": "CREDIT",
    "amount": 150.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T14:02:11Z",
    "metadata": {
      "source": "mainframe-batch",
      "batchId": "B-9042"
    }
  }'
```

### Submit Event (DEBIT)
```bash
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{
    "eventId": "evt-002",
    "accountId": "acct-123",
    "type": "DEBIT",
    "amount": 50.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T15:02:11Z"
  }'
```

### Get Event by ID
```bash
curl http://localhost:8080/events/evt-001
```

Response:
```json
{
  "eventId": "evt-001",
  "accountId": "acct-123",
  "type": "CREDIT",
  "amount": 150.00,
  "currency": "USD",
  "eventTimestamp": "2026-05-15T14:02:11Z",
  "recordedAt": "2026-05-15T14:02:12Z",
  "metadata": "{\"source\":\"mainframe-batch\",\"batchId\":\"B-9042\"}"
}
```

### List Events for Account
```bash
curl "http://localhost:8080/events?account=acct-123"
```

Response:
```json
[
  {
    "eventId": "evt-001",
    "accountId": "acct-123",
    "type": "CREDIT",
    "amount": 150.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T14:02:11Z"
  },
  {
    "eventId": "evt-002",
    "accountId": "acct-123",
    "type": "DEBIT",
    "amount": 50.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T15:02:11Z"
  }
]
```

---

## Account Management

### Get Account Balance
```bash
curl http://localhost:8081/accounts/acct-123/balance
```

Response:
```json
{
  "accountId": "acct-123",
  "balance": 100.00,
  "currency": "USD"
}
```

### Get Account Details
```bash
curl http://localhost:8081/accounts/acct-123
```

Response:
```json
{
  "accountId": "acct-123",
  "balance": 100.00,
  "recentTransactions": [
    {
      "eventId": "evt-001",
      "accountId": "acct-123",
      "type": "CREDIT",
      "amount": 150.00,
      "eventTimestamp": "2026-05-15T14:02:11Z",
      "processedAt": "2026-05-15T14:02:12Z"
    },
    {
      "eventId": "evt-002",
      "accountId": "acct-123",
      "type": "DEBIT",
      "amount": 50.00,
      "eventTimestamp": "2026-05-15T15:02:11Z",
      "processedAt": "2026-05-15T15:02:12Z"
    }
  ]
}
```

---

## Error Scenarios

### Missing Required Field
```bash
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{"eventId": "evt-001"}'
```

Response (400 Bad Request):
```json
{
  "error": "VALIDATION_ERROR",
  "message": "accountId is required",
  "status": 400,
  "traceId": "12345-67890"
}
```

### Invalid Amount
```bash
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{
    "eventId": "evt-001",
    "accountId": "acct-123",
    "type": "CREDIT",
    "amount": -50.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T14:02:11Z"
  }'
```

Response (400 Bad Request):
```json
{
  "error": "VALIDATION_ERROR",
  "message": "amount must be greater than 0",
  "status": 400,
  "traceId": "12345-67890"
}
```

### Duplicate Event (Idempotency)
```bash
# First submission
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{
    "eventId": "evt-dup-001",
    "accountId": "acct-456",
    "type": "CREDIT",
    "amount": 100.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T14:02:11Z"
  }'

# Second submission (duplicate)
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{
    "eventId": "evt-dup-001",
    "accountId": "acct-456",
    "type": "CREDIT",
    "amount": 100.00,
    "currency": "USD",
    "eventTimestamp": "2026-05-15T14:02:11Z"
  }'
```

Response (409 Conflict):
```json
{
  "eventId": "evt-dup-001",
  "accountId": "acct-456",
  "type": "CREDIT",
  "amount": 100.00
}
```

### Account Service Unavailable
When Account Service (port 8081) is down and circuit breaker opens:

```bash
curl -X POST http://localhost:8080/events \
  -H "Content-Type: application/json" \
  -d '{...}'
```

Response (503 Service Unavailable):
```json
{
  "error": "SERVICE_UNAVAILABLE",
  "message": "Account Service is unavailable. Please try again later.",
  "status": 503,
  "traceId": "12345-67890"
}
```

---

## Trace Propagation Example

When you submit an event, trace IDs are automatically generated and propagated:

1. Gateway receives request → generates UUID trace ID
2. Logs event with trace ID
3. Calls Account Service with X-Trace-ID header
4. Account Service receives and logs with same trace ID

Example Log Output:

```
Gateway:
[2026-05-15 14:02:11.123] INFO gateway - traceId=abc-123-def, accountId=acct-123, message=Event stored locally

Account Service:
[2026-05-15 14:02:11.456] INFO account-service - traceId=abc-123-def, accountId=acct-123, message=Transaction applied
```

Both logs have the same `traceId` for correlation.

---

## Testing Scenarios

### Out-of-Order Events
```bash
# Submit event with later timestamp first
curl -X POST http://localhost:8080/events -d '{
  "eventId": "evt-order-1",
  "accountId": "acct-order",
  "type": "CREDIT",
  "amount": 100,
  "currency": "USD",
  "eventTimestamp": "2026-05-15T15:00:00Z"
}'

# Submit event with earlier timestamp
curl -X POST http://localhost:8080/events -d '{
  "eventId": "evt-order-2",
  "accountId": "acct-order",
  "type": "DEBIT",
  "amount": 30,
  "currency": "USD",
  "eventTimestamp": "2026-05-15T14:00:00Z"
}'

# Get events - they will be sorted by timestamp
curl "http://localhost:8080/events?account=acct-order"
# Shows evt-order-2 first (earlier timestamp), then evt-order-1
```

### Calculate Correct Balance
```bash
# Balance should be 100 - 30 = 70, regardless of submission order
curl http://localhost:8081/accounts/acct-order/balance
# Returns: {"balance": 70}
```
