package com.eventledger.account;

import com.eventledger.account.controller.AccountController;
import com.eventledger.account.domain.BalanceResponse;
import com.eventledger.account.domain.TransactionRequest;
import com.eventledger.account.service.AccountService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.ArrayList;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@SpringBootTest
@AutoConfigureMockMvc
public class AccountControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private AccountService accountService;

    @BeforeEach
    public void setUp() {
        reset(accountService);
    }

    @Test
    public void testHealthCheck() throws Exception {
        mockMvc.perform(get("/health"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status").value("UP"));
    }

    @Test
    public void testApplyTransaction() throws Exception {
        String transactionPayload = """
                {
                    "eventId": "evt-001",
                    "type": "CREDIT",
                    "amount": 150.00,
                    "eventTimestamp": "2026-05-15T14:02:11Z"
                }""";

        doNothing().when(accountService).applyTransaction(any(), any(), any());

        mockMvc.perform(post("/accounts/acct-123/transactions")
                .header("X-Trace-ID", "trace-123")
                .contentType(MediaType.APPLICATION_JSON)
                .content(transactionPayload))
                .andExpect(status().isCreated());
    }

    @Test
    public void testGetBalance() throws Exception {
        when(accountService.calculateBalance("acct-123"))
                .thenReturn(BigDecimal.valueOf(1000.00));

        mockMvc.perform(get("/accounts/acct-123/balance"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.balance").value(1000.00));
    }

    @Test
    public void testGetAccountDetails() throws Exception {
        when(accountService.calculateBalance("acct-123"))
                .thenReturn(BigDecimal.valueOf(1000.00));
        when(accountService.getAccountTransactions("acct-123"))
                .thenReturn(new ArrayList<>());

        mockMvc.perform(get("/accounts/acct-123"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.accountId").value("acct-123"))
                .andExpect(jsonPath("$.balance").value(1000.00));
    }
}
