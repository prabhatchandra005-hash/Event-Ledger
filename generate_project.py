#!/usr/bin/env python3
"""
Event Ledger Project Structure Generator
Generates complete project structure with Gateway and Account Service modules
"""

from pathlib import Path

BASE_PATH = Path(r"C:\Users\prabh\IdeaProjects\Test")

# Directory structure
DIRECTORIES = [
    "gateway/src/main/java/com/eventledger/gateway",
    "gateway/src/main/resources",
    "gateway/src/test/java/com/eventledger/gateway",
    "account-service/src/main/java/com/eventledger/account",
    "account-service/src/main/resources",
    "account-service/src/test/java/com/eventledger/account",
]

# Gateway Java Files
GATEWAY_EVENT = '''package com.eventledger.gateway;

import java.time.LocalDateTime;
import javax.persistence.*;

@Entity
@Table(name = "events")
public class Event {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private String transactionId;

    @Column(nullable = false)
    private String type;

    @Column(nullable = false)
    private Long accountId;

    @Column(nullable = false)
    private Double amount;

    @Column(length = 500)
    private String description;

    @Column(nullable = false)
    private LocalDateTime timestamp;

    @Column(nullable = false)
    private String status;

    public Event() {
    }

    public Event(String transactionId, String type, Long accountId, Double amount, 
                 String description, String status) {
        this.transactionId = transactionId;
        this.type = type;
        this.accountId = accountId;
        this.amount = amount;
        this.description = description;
        this.timestamp = LocalDateTime.now();
        this.status = status;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getTransactionId() {
        return transactionId;
    }

    public void setTransactionId(String transactionId) {
        this.transactionId = transactionId;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public Long getAccountId() {
        return accountId;
    }

    public void setAccountId(Long accountId) {
        this.accountId = accountId;
    }

    public Double getAmount() {
        return amount;
    }

    public void setAmount(Double amount) {
        this.amount = amount;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public LocalDateTime getTimestamp() {
        return timestamp;
    }

    public void setTimestamp(LocalDateTime timestamp) {
        this.timestamp = timestamp;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
'''

GATEWAY_EVENT_REPOSITORY = '''package com.eventledger.gateway;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;

@Repository
public interface EventRepository extends JpaRepository<Event, Long> {
    Optional<Event> findByTransactionId(String transactionId);
    List<Event> findByAccountId(Long accountId);
    List<Event> findByType(String type);
    List<Event> findByStatus(String status);
}
'''

GATEWAY_EVENT_REQUEST = '''package com.eventledger.gateway;

public class EventRequest {
    private String transactionId;
    private String type;
    private Long accountId;
    private Double amount;
    private String description;

    public EventRequest() {
    }

    public EventRequest(String transactionId, String type, Long accountId, 
                       Double amount, String description) {
        this.transactionId = transactionId;
        this.type = type;
        this.accountId = accountId;
        this.amount = amount;
        this.description = description;
    }

    public String getTransactionId() {
        return transactionId;
    }

    public void setTransactionId(String transactionId) {
        this.transactionId = transactionId;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public Long getAccountId() {
        return accountId;
    }

    public void setAccountId(Long accountId) {
        this.accountId = accountId;
    }

    public Double getAmount() {
        return amount;
    }

    public void setAmount(Double amount) {
        this.amount = amount;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }
}
'''

GATEWAY_ERROR_RESPONSE = '''package com.eventledger.gateway;

import java.time.LocalDateTime;

public class ErrorResponse {
    private int status;
    private String message;
    private String error;
    private LocalDateTime timestamp;
    private String path;

    public ErrorResponse() {
    }

    public ErrorResponse(int status, String message, String error, String path) {
        this.status = status;
        this.message = message;
        this.error = error;
        this.timestamp = LocalDateTime.now();
        this.path = path;
    }

    public int getStatus() {
        return status;
    }

    public void setStatus(int status) {
        this.status = status;
    }

    public String getMessage() {
        return message;
    }

    public void setMessage(String message) {
        this.message = message;
    }

    public String getError() {
        return error;
    }

    public void setError(String error) {
        this.error = error;
    }

    public LocalDateTime getTimestamp() {
        return timestamp;
    }

    public void setTimestamp(LocalDateTime timestamp) {
        this.timestamp = timestamp;
    }

    public String getPath() {
        return path;
    }

    public void setPath(String path) {
        this.path = path;
    }
}
'''

GATEWAY_EVENT_SERVICE = '''package com.eventledger.gateway;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class EventService {
    @Autowired
    private EventRepository eventRepository;

    @Autowired
    private AccountServiceClient accountServiceClient;

    public Event createEvent(EventRequest request) {
        Event event = new Event(
            request.getTransactionId(),
            request.getType(),
            request.getAccountId(),
            request.getAmount(),
            request.getDescription(),
            "PENDING"
        );
        return eventRepository.save(event);
    }

    public Optional<Event> getEventById(Long id) {
        return eventRepository.findById(id);
    }

    public Optional<Event> getEventByTransactionId(String transactionId) {
        return eventRepository.findByTransactionId(transactionId);
    }

    public List<Event> getEventsByAccountId(Long accountId) {
        return eventRepository.findByAccountId(accountId);
    }

    public List<Event> getAllEvents() {
        return eventRepository.findAll();
    }

    public Event updateEventStatus(Long id, String status) {
        Optional<Event> event = eventRepository.findById(id);
        if (event.isPresent()) {
            Event e = event.get();
            e.setStatus(status);
            return eventRepository.save(e);
        }
        return null;
    }

    public void deleteEvent(Long id) {
        eventRepository.deleteById(id);
    }

    public BalanceResponse getAccountBalance(Long accountId) {
        return accountServiceClient.getBalance(accountId);
    }
}
'''

GATEWAY_ACCOUNT_SERVICE_CLIENT = '''package com.eventledger.gateway;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;

@FeignClient(name = "account-service", url = "http://localhost:8081")
public interface AccountServiceClient {
    @GetMapping("/api/accounts/{accountId}/balance")
    BalanceResponse getBalance(@PathVariable("accountId") Long accountId);
}
'''

GATEWAY_EVENT_CONTROLLER = '''package com.eventledger.gateway;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/events")
public class EventController {
    @Autowired
    private EventService eventService;

    @PostMapping
    public ResponseEntity<Event> createEvent(@RequestBody EventRequest request) {
        Event event = eventService.createEvent(request);
        return ResponseEntity.status(HttpStatus.CREATED).body(event);
    }

    @GetMapping("/{id}")
    public ResponseEntity<Event> getEvent(@PathVariable Long id) {
        Optional<Event> event = eventService.getEventById(id);
        return event.map(ResponseEntity::ok)
                   .orElseGet(() -> ResponseEntity.notFound().build());
    }

    @GetMapping("/transaction/{transactionId}")
    public ResponseEntity<Event> getEventByTransactionId(@PathVariable String transactionId) {
        Optional<Event> event = eventService.getEventByTransactionId(transactionId);
        return event.map(ResponseEntity::ok)
                   .orElseGet(() -> ResponseEntity.notFound().build());
    }

    @GetMapping("/account/{accountId}")
    public ResponseEntity<List<Event>> getEventsByAccountId(@PathVariable Long accountId) {
        List<Event> events = eventService.getEventsByAccountId(accountId);
        return ResponseEntity.ok(events);
    }

    @GetMapping
    public ResponseEntity<List<Event>> getAllEvents() {
        List<Event> events = eventService.getAllEvents();
        return ResponseEntity.ok(events);
    }

    @PutMapping("/{id}/status")
    public ResponseEntity<Event> updateEventStatus(@PathVariable Long id, 
                                                   @RequestParam String status) {
        Event event = eventService.updateEventStatus(id, status);
        if (event != null) {
            return ResponseEntity.ok(event);
        }
        return ResponseEntity.notFound().build();
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteEvent(@PathVariable Long id) {
        eventService.deleteEvent(id);
        return ResponseEntity.noContent().build();
    }

    @GetMapping("/account/{accountId}/balance")
    public ResponseEntity<BalanceResponse> getAccountBalance(@PathVariable Long accountId) {
        try {
            BalanceResponse balance = eventService.getAccountBalance(accountId);
            return ResponseEntity.ok(balance);
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).build();
        }
    }
}
'''

GATEWAY_APPLICATION = '''package com.eventledger.gateway;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.openfeign.EnableFeignClients;

@SpringBootApplication
@EnableFeignClients
public class GatewayApplication {
    public static void main(String[] args) {
        SpringApplication.run(GatewayApplication.class, args);
    }
}
'''

GATEWAY_APPLICATION_YML = '''spring:
  application:
    name: event-gateway-service
  datasource:
    url: jdbc:mysql://localhost:3306/event_ledger_gateway?useSSL=false&serverTimezone=UTC&allowPublicKeyRetrieval=true
    username: root
    password: password
    driver-class-name: com.mysql.cj.jdbc.Driver
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: true
    properties:
      hibernate:
        dialect: org.hibernate.dialect.MySQL8Dialect
        format_sql: true

server:
  port: 8080
  servlet:
    context-path: /

logging:
  level:
    root: INFO
    com.eventledger: DEBUG
'''

GATEWAY_TEST = '''package com.eventledger.gateway;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.ActiveProfiles;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
@ActiveProfiles("test")
public class GatewayApplicationTests {
    @Autowired
    private EventRepository eventRepository;

    @Autowired
    private EventService eventService;

    @Test
    public void contextLoads() {
        assertNotNull(eventRepository);
        assertNotNull(eventService);
    }

    @Test
    public void testCreateEvent() {
        EventRequest request = new EventRequest(
            "TXN-001",
            "DEPOSIT",
            1L,
            500.0,
            "Initial deposit"
        );
        
        Event event = eventService.createEvent(request);
        assertNotNull(event.getId());
        assertEquals("TXN-001", event.getTransactionId());
        assertEquals("PENDING", event.getStatus());
    }
}
'''

# Account Service Java Files
ACCOUNT_TRANSACTION = '''package com.eventledger.account;

import java.time.LocalDateTime;
import javax.persistence.*;

@Entity
@Table(name = "transactions")
public class Transaction {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private Long accountId;

    @Column(nullable = false)
    private String type;

    @Column(nullable = false)
    private Double amount;

    @Column(nullable = false)
    private Double balanceBefore;

    @Column(nullable = false)
    private Double balanceAfter;

    @Column(length = 500)
    private String description;

    @Column(nullable = false)
    private LocalDateTime transactionDate;

    @Column(nullable = false)
    private String status;

    public Transaction() {
    }

    public Transaction(Long accountId, String type, Double amount, Double balanceBefore,
                      Double balanceAfter, String description, String status) {
        this.accountId = accountId;
        this.type = type;
        this.amount = amount;
        this.balanceBefore = balanceBefore;
        this.balanceAfter = balanceAfter;
        this.description = description;
        this.transactionDate = LocalDateTime.now();
        this.status = status;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public Long getAccountId() {
        return accountId;
    }

    public void setAccountId(Long accountId) {
        this.accountId = accountId;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public Double getAmount() {
        return amount;
    }

    public void setAmount(Double amount) {
        this.amount = amount;
    }

    public Double getBalanceBefore() {
        return balanceBefore;
    }

    public void setBalanceBefore(Double balanceBefore) {
        this.balanceBefore = balanceBefore;
    }

    public Double getBalanceAfter() {
        return balanceAfter;
    }

    public void setBalanceAfter(Double balanceAfter) {
        this.balanceAfter = balanceAfter;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public LocalDateTime getTransactionDate() {
        return transactionDate;
    }

    public void setTransactionDate(LocalDateTime transactionDate) {
        this.transactionDate = transactionDate;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
'''

ACCOUNT_TRANSACTION_REPOSITORY = '''package com.eventledger.account;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;

@Repository
public interface TransactionRepository extends JpaRepository<Transaction, Long> {
    List<Transaction> findByAccountId(Long accountId);
    List<Transaction> findByAccountIdOrderByTransactionDateDesc(Long accountId);
    List<Transaction> findByType(String type);
    List<Transaction> findByStatus(String status);
}
'''

ACCOUNT_BALANCE_RESPONSE = '''package com.eventledger.account;

public class BalanceResponse {
    private Long accountId;
    private Double currentBalance;
    private String currency;
    private String status;

    public BalanceResponse() {
    }

    public BalanceResponse(Long accountId, Double currentBalance, String currency, String status) {
        this.accountId = accountId;
        this.currentBalance = currentBalance;
        this.currency = currency;
        this.status = status;
    }

    public Long getAccountId() {
        return accountId;
    }

    public void setAccountId(Long accountId) {
        this.accountId = accountId;
    }

    public Double getCurrentBalance() {
        return currentBalance;
    }

    public void setCurrentBalance(Double currentBalance) {
        this.currentBalance = currentBalance;
    }

    public String getCurrency() {
        return currency;
    }

    public void setCurrency(String currency) {
        this.currency = currency;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
'''

ACCOUNT_TRANSACTION_REQUEST = '''package com.eventledger.account;

public class TransactionRequest {
    private Long accountId;
    private String type;
    private Double amount;
    private String description;

    public TransactionRequest() {
    }

    public TransactionRequest(Long accountId, String type, Double amount, String description) {
        this.accountId = accountId;
        this.type = type;
        this.amount = amount;
        this.description = description;
    }

    public Long getAccountId() {
        return accountId;
    }

    public void setAccountId(Long accountId) {
        this.accountId = accountId;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public Double getAmount() {
        return amount;
    }

    public void setAmount(Double amount) {
        this.amount = amount;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }
}
'''

ACCOUNT_SERVICE = '''package com.eventledger.account;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class AccountService {
    private static final String DEFAULT_CURRENCY = "USD";
    private static final Double INITIAL_BALANCE = 1000.0;

    @Autowired
    private TransactionRepository transactionRepository;

    public BalanceResponse getBalance(Long accountId) {
        Double balance = calculateBalance(accountId);
        return new BalanceResponse(accountId, balance, DEFAULT_CURRENCY, "ACTIVE");
    }

    private Double calculateBalance(Long accountId) {
        Double balance = INITIAL_BALANCE;
        List<Transaction> transactions = transactionRepository
            .findByAccountIdOrderByTransactionDateDesc(accountId);
        
        if (!transactions.isEmpty()) {
            balance = transactions.get(0).getBalanceAfter();
        }
        return balance;
    }

    public Transaction processTransaction(TransactionRequest request) {
        Double currentBalance = calculateBalance(request.getAccountId());
        Double newBalance = currentBalance;

        if ("DEPOSIT".equals(request.getType())) {
            newBalance = currentBalance + request.getAmount();
        } else if ("WITHDRAWAL".equals(request.getType())) {
            if (currentBalance < request.getAmount()) {
                throw new IllegalArgumentException("Insufficient funds");
            }
            newBalance = currentBalance - request.getAmount();
        }

        Transaction transaction = new Transaction(
            request.getAccountId(),
            request.getType(),
            request.getAmount(),
            currentBalance,
            newBalance,
            request.getDescription(),
            "COMPLETED"
        );

        return transactionRepository.save(transaction);
    }

    public List<Transaction> getTransactionsByAccountId(Long accountId) {
        return transactionRepository.findByAccountIdOrderByTransactionDateDesc(accountId);
    }

    public Optional<Transaction> getTransactionById(Long id) {
        return transactionRepository.findById(id);
    }

    public List<Transaction> getAllTransactions() {
        return transactionRepository.findAll();
    }
}
'''

ACCOUNT_CONTROLLER = '''package com.eventledger.account;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/accounts")
public class AccountController {
    @Autowired
    private AccountService accountService;

    @GetMapping("/{accountId}/balance")
    public ResponseEntity<BalanceResponse> getBalance(@PathVariable Long accountId) {
        BalanceResponse balance = accountService.getBalance(accountId);
        return ResponseEntity.ok(balance);
    }

    @PostMapping("/transactions")
    public ResponseEntity<Transaction> processTransaction(@RequestBody TransactionRequest request) {
        try {
            Transaction transaction = accountService.processTransaction(request);
            return ResponseEntity.status(HttpStatus.CREATED).body(transaction);
        } catch (IllegalArgumentException e) {
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).build();
        }
    }

    @GetMapping("/{accountId}/transactions")
    public ResponseEntity<List<Transaction>> getTransactions(@PathVariable Long accountId) {
        List<Transaction> transactions = accountService.getTransactionsByAccountId(accountId);
        return ResponseEntity.ok(transactions);
    }

    @GetMapping("/transactions/{transactionId}")
    public ResponseEntity<Transaction> getTransaction(@PathVariable Long transactionId) {
        Optional<Transaction> transaction = accountService.getTransactionById(transactionId);
        return transaction.map(ResponseEntity::ok)
                         .orElseGet(() -> ResponseEntity.notFound().build());
    }

    @GetMapping("/transactions")
    public ResponseEntity<List<Transaction>> getAllTransactions() {
        List<Transaction> transactions = accountService.getAllTransactions();
        return ResponseEntity.ok(transactions);
    }
}
'''

ACCOUNT_SERVICE_APPLICATION = '''package com.eventledger.account;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class AccountServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(AccountServiceApplication.class, args);
    }
}
'''

ACCOUNT_APPLICATION_YML = '''spring:
  application:
    name: account-service
  datasource:
    url: jdbc:mysql://localhost:3306/event_ledger_account?useSSL=false&serverTimezone=UTC&allowPublicKeyRetrieval=true
    username: root
    password: password
    driver-class-name: com.mysql.cj.jdbc.Driver
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: true
    properties:
      hibernate:
        dialect: org.hibernate.dialect.MySQL8Dialect
        format_sql: true

server:
  port: 8081
  servlet:
    context-path: /

logging:
  level:
    root: INFO
    com.eventledger: DEBUG
'''

ACCOUNT_TEST = '''package com.eventledger.account;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.ActiveProfiles;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
@ActiveProfiles("test")
public class AccountServiceApplicationTests {
    @Autowired
    private TransactionRepository transactionRepository;

    @Autowired
    private AccountService accountService;

    @Test
    public void contextLoads() {
        assertNotNull(transactionRepository);
        assertNotNull(accountService);
    }

    @Test
    public void testGetBalance() {
        BalanceResponse balance = accountService.getBalance(1L);
        assertNotNull(balance);
        assertEquals(1L, balance.getAccountId());
        assertTrue(balance.getCurrentBalance() > 0);
    }

    @Test
    public void testProcessDeposit() {
        TransactionRequest request = new TransactionRequest(1L, "DEPOSIT", 100.0, "Test deposit");
        Transaction transaction = accountService.processTransaction(request);
        
        assertNotNull(transaction.getId());
        assertEquals("DEPOSIT", transaction.getType());
        assertEquals(100.0, transaction.getAmount());
        assertEquals("COMPLETED", transaction.getStatus());
    }
}
'''

def create_directories():
    """Create all necessary directories"""
    for directory in DIRECTORIES:
        dir_path = BASE_PATH / directory
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"Created: {dir_path}")

def create_gateway_files():
    """Create Gateway module files"""
    base = BASE_PATH / "gateway" / "src" / "main" / "java" / "com" / "eventledger" / "gateway"
    test_base = BASE_PATH / "gateway" / "src" / "test" / "java" / "com" / "eventledger" / "gateway"
    resources_base = BASE_PATH / "gateway" / "src" / "main" / "resources"

    files = {
        base / "Event.java": GATEWAY_EVENT,
        base / "EventRepository.java": GATEWAY_EVENT_REPOSITORY,
        base / "EventRequest.java": GATEWAY_EVENT_REQUEST,
        base / "ErrorResponse.java": GATEWAY_ERROR_RESPONSE,
        base / "EventService.java": GATEWAY_EVENT_SERVICE,
        base / "AccountServiceClient.java": GATEWAY_ACCOUNT_SERVICE_CLIENT,
        base / "EventController.java": GATEWAY_EVENT_CONTROLLER,
        base / "GatewayApplication.java": GATEWAY_APPLICATION,
        resources_base / "application.yml": GATEWAY_APPLICATION_YML,
        test_base / "GatewayApplicationTests.java": GATEWAY_TEST,
    }

    for file_path, content in files.items():
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created: {file_path}")

def create_account_files():
    """Create Account Service module files"""
    base = BASE_PATH / "account-service" / "src" / "main" / "java" / "com" / "eventledger" / "account"
    test_base = BASE_PATH / "account-service" / "src" / "test" / "java" / "com" / "eventledger" / "account"
    resources_base = BASE_PATH / "account-service" / "src" / "main" / "resources"

    files = {
        base / "Transaction.java": ACCOUNT_TRANSACTION,
        base / "TransactionRepository.java": ACCOUNT_TRANSACTION_REPOSITORY,
        base / "BalanceResponse.java": ACCOUNT_BALANCE_RESPONSE,
        base / "TransactionRequest.java": ACCOUNT_TRANSACTION_REQUEST,
        base / "AccountService.java": ACCOUNT_SERVICE,
        base / "AccountController.java": ACCOUNT_CONTROLLER,
        base / "AccountServiceApplication.java": ACCOUNT_SERVICE_APPLICATION,
        resources_base / "application.yml": ACCOUNT_APPLICATION_YML,
        test_base / "AccountServiceApplicationTests.java": ACCOUNT_TEST,
    }

    for file_path, content in files.items():
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created: {file_path}")

def main():
    print("=" * 70)
    print("Event Ledger Project Structure Generator")
    print("=" * 70)
    print()

    try:
        print("[1/3] Creating directories...")
        create_directories()
        print()

        print("[2/3] Creating Gateway module files...")
        create_gateway_files()
        print()

        print("[3/3] Creating Account Service module files...")
        create_account_files()
        print()

        print("=" * 70)
        print("✓ Project structure created successfully!")
        print("=" * 70)
        print()
        print("Project structure:")
        print("  gateway/")
        print("    └── src/main/java/com/eventledger/gateway/")
        print("    └── src/main/resources/")
        print("    └── src/test/java/com/eventledger/gateway/")
        print("  account-service/")
        print("    └── src/main/java/com/eventledger/account/")
        print("    └── src/main/resources/")
        print("    └── src/test/java/com/eventledger/account/")
        print()
        print("Total files created: 20")
        print("  - 8 Gateway service files")
        print("  - 8 Account service files")
        print("  - 2 Configuration files (application.yml)")
        print("  - 2 Test files")

    except Exception as e:
        print(f"✗ Error: {e}")
        raise

if __name__ == "__main__":
    main()
