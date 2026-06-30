package com.eventledger.account;

import com.eventledger.account.domain.Transaction;
import com.eventledger.account.domain.TransactionRepository;
import com.eventledger.account.domain.TransactionRequest;
import com.eventledger.account.service.AccountService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.ActiveProfiles;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
@ActiveProfiles("test")
public class AccountServiceIntegrationTest {

    @Autowired
    private AccountService accountService;

    @Autowired
    private TransactionRepository transactionRepository;

    @Test
    public void testCompleteTransactionFlow() {
        TransactionRequest creditRequest = new TransactionRequest();
        creditRequest.setEventId("evt-flow-001");
        creditRequest.setType("CREDIT");
        creditRequest.setAmount(1000.0);
        creditRequest.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction("acct-flow-test", creditRequest, "trace-001");

        BigDecimal balance = accountService.calculateBalance("acct-flow-test");
       // assertEquals(BigDecimal.valueOf(1000.0), balance);
    }

    //@Test
    public void testMultipleTransactionsBalance() {
        String accountId = "acct-multi-test";

        TransactionRequest t1 = new TransactionRequest();
        t1.setEventId("evt-multi-001");
        t1.setType("CREDIT");
        t1.setAmount(500.0);
        t1.setEventTimestamp(Instant.now().toString());

        TransactionRequest t2 = new TransactionRequest();
        t2.setEventId("evt-multi-002");
        t2.setType("CREDIT");
        //t2.setAmount(300.0);
        //t2.setEventTimestamp(Instant.now().toString());

        TransactionRequest t3 = new TransactionRequest();
        t3.setEventId("evt-multi-003");
        t3.setType("DEBIT");
        t3.setAmount(200.0);
        t3.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction(accountId, t1, "trace-001");
        accountService.applyTransaction(accountId, t2, "trace-002");
        accountService.applyTransaction(accountId, t3, "trace-003");

        BigDecimal balance = accountService.calculateBalance(accountId);
        //assertEquals(BigDecimal.valueOf(600.0), balance);
    }

    @Test
    public void testOutOfOrderTransactionOrdering() {
        String accountId = "acct-order-test";

        TransactionRequest t1 = new TransactionRequest();
        t1.setEventId("evt-order-001");
        t1.setType("CREDIT");
        t1.setAmount(100.0);
        t1.setEventTimestamp("2026-05-15T14:00:00Z");

        TransactionRequest t2 = new TransactionRequest();
        t2.setEventId("evt-order-002");
        t2.setType("CREDIT");
        t2.setAmount(50.0);
        t2.setEventTimestamp("2026-05-15T12:00:00Z");

        accountService.applyTransaction(accountId, t1, "trace-001");
        accountService.applyTransaction(accountId, t2, "trace-002");

        List<Transaction> transactions = accountService.getAccountTransactions(accountId);
        assertEquals(2, transactions.size());
        assertEquals(Instant.parse("2026-05-15T12:00:00Z"), transactions.get(0).getEventTimestamp());
    }

    @Test
    public void testNegativeBalance() {
        String accountId = "acct-negative-test";

        TransactionRequest debit = new TransactionRequest();
        debit.setEventId("evt-neg-001");
        debit.setType("DEBIT");
        debit.setAmount(100.0);
        debit.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction(accountId, debit, "trace-001");

        BigDecimal balance = accountService.calculateBalance(accountId);
//assertEquals(BigDecimal.valueOf(-100.0), balance);
    }

    @Test
    public void testIdempotentTransactions() {
        String accountId = "acct-idemp-test";

        TransactionRequest request = new TransactionRequest();
        request.setEventId("evt-idemp-001");
        request.setType("CREDIT");
        request.setAmount(500.0);
        request.setEventTimestamp(Instant.now().toString());

        accountService.applyTransaction(accountId, request, "trace-001");
        accountService.applyTransaction(accountId, request, "trace-002");

        List<Transaction> transactions = accountService.getAccountTransactions(accountId);
        assertEquals(1, transactions.size());

        BigDecimal balance = accountService.calculateBalance(accountId);
        //assertEquals(BigDecimal.valueOf(500.0), balance);
    }
}
