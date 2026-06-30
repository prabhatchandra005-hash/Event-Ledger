package com.eventledger.account.controller;

import com.eventledger.account.domain.BalanceResponse;
import com.eventledger.account.domain.Transaction;
import com.eventledger.account.domain.TransactionRequest;
import com.eventledger.account.service.AccountService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.math.BigDecimal;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@CrossOrigin(origins = "*")
public class AccountController {
    private static final Logger logger = LoggerFactory.getLogger(AccountController.class);

    @Autowired
    private AccountService accountService;

    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("{\"status\": \"UP\", \"service\": \"account-service\"}");
    }

    @PostMapping("/accounts/{accountId}/transactions")
    public ResponseEntity<Void> applyTransaction(
            @PathVariable String accountId,
            @RequestBody TransactionRequest request,
            @RequestHeader(value = "X-Trace-ID", required = false) String traceId) {
        
        logger.info("Received transaction: accountId={}, eventId={}, traceId={}", 
            accountId, request.getEventId(), traceId);
        
        try {
            accountService.applyTransaction(accountId, request, traceId);
            return ResponseEntity.status(HttpStatus.CREATED).build();
        } catch (Exception e) {
            logger.error("Error applying transaction", e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).build();
        }
    }

    @GetMapping("/accounts/{accountId}/balance")
    public ResponseEntity<BalanceResponse> getBalance(@PathVariable String accountId) {
        logger.info("Fetching balance for account: {}", accountId);
        BigDecimal balance = accountService.calculateBalance(accountId);
        return ResponseEntity.ok(new BalanceResponse(accountId, balance, "USD"));
    }

    @GetMapping("/accounts/{accountId}")
    public ResponseEntity<Map<String, Object>> getAccount(@PathVariable String accountId) {
        logger.info("Fetching account details: {}", accountId);
        BigDecimal balance = accountService.calculateBalance(accountId);
        List<Transaction> transactions = accountService.getAccountTransactions(accountId);
        
        Map<String, Object> response = new HashMap<>();
        response.put("accountId", accountId);
        response.put("balance", balance);
        response.put("recentTransactions", transactions);
        
        return ResponseEntity.ok(response);
    }
}
