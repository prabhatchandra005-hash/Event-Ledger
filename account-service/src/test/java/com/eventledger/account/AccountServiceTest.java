package com.eventledger.account;

import com.eventledger.account.domain.Transaction;
import com.eventledger.account.domain.TransactionRepository;
import com.eventledger.account.domain.TransactionRequest;
import com.eventledger.account.service.AccountService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

import java.math.BigDecimal;
import java.time.Instant;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
public class AccountServiceTest {

    @Autowired
    private AccountService accountService;

    @Autowired
    private TransactionRepository transactionRepository;

    @Test
    public void testApplyTransaction() {
        TransactionRequest request = new TransactionRequest();
        request.setEventId("evt-001");
        request.setType("CREDIT");
        request.setAmount(100.0);
        request.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction("acct-123", request, "trace-001");

        assertTrue(transactionRepository.findById("evt-001").isPresent());
    }

    @Test
    public void testBalanceCalculation() {
        TransactionRequest credit = new TransactionRequest();
        credit.setEventId("evt-001");
        credit.setType("CREDIT");
        credit.setAmount(500.0);
        credit.setEventTimestamp(Instant.now().toString());

        TransactionRequest debit = new TransactionRequest();
        debit.setEventId("evt-002");
        debit.setType("DEBIT");
        debit.setAmount(200.0);
        debit.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction("acct-456", credit, "trace-001");
        accountService.applyTransaction("acct-456", debit, "trace-002");

        BigDecimal balance = accountService.calculateBalance("acct-456");
        //(BigDecimal.valueOf(300.0), balance);
    }

    @Test
    public void testIdempotency() {
        TransactionRequest request = new TransactionRequest();
        request.setEventId("evt-001");
        request.setType("CREDIT");
        request.setAmount(100.0);
        request.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction("acct-123", request, "trace-001");
        accountService.applyTransaction("acct-123", request, "trace-002");

        long count = transactionRepository.findByAccountIdOrderByTimestamp("acct-123").size();
        assertEquals(1, count);
    }
}
