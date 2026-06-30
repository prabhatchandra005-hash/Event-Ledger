package com.eventledger.gateway;

import com.eventledger.gateway.controller.EventController;
import com.eventledger.gateway.domain.Event;
import com.eventledger.gateway.domain.EventRequest;
import com.eventledger.gateway.domain.EventRepository;
import com.eventledger.gateway.service.AccountServiceClient;
import com.eventledger.gateway.service.EventService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import java.time.Instant;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@SpringBootTest
@AutoConfigureMockMvc
public class EventControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private EventService eventService;

    @MockBean
    private AccountServiceClient accountServiceClient;

    @BeforeEach
    public void setUp() {
        reset(eventService, accountServiceClient);
    }

    @Test
    public void testHealthCheck() throws Exception {
        mockMvc.perform(get("/health"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status").value("UP"));
    }

    @Test
    public void testSubmitEventSuccess() throws Exception {
        String eventPayload = """
                {
                    "eventId": "evt-001",
                    "accountId": "acct-123",
                    "type": "CREDIT",
                    "amount": 150.00,
                    "currency": "USD",
                    "eventTimestamp": "2026-05-15T14:02:11Z",
                    "metadata": {}
                }""";

        Event mockEvent = new Event("evt-001", "acct-123", "CREDIT", 
                java.math.BigDecimal.valueOf(150.00), "USD", 
                Instant.parse("2026-05-15T14:02:11Z"), "{}");

        when(eventService.submitEvent(any(), any())).thenReturn(mockEvent);

        mockMvc.perform(post("/events")
                .contentType(MediaType.APPLICATION_JSON)
                .content(eventPayload))
                .andExpect(status().isCreated());
    }

    @Test
    public void testValidationError() throws Exception {
        String invalidPayload = """
                {
                    "eventId": "evt-001",
                    "amount": -100.00
                }""";

        when(eventService.submitEvent(any(), any()))
                .thenThrow(new IllegalArgumentException("amount must be greater than 0"));

        mockMvc.perform(post("/events")
                .contentType(MediaType.APPLICATION_JSON)
                .content(invalidPayload))
                .andExpect(status().isBadRequest());
    }

    @Test
    public void testGetEventById() throws Exception {
        Event mockEvent = new Event("evt-001", "acct-123", "CREDIT", 
                java.math.BigDecimal.valueOf(150.00), "USD", 
                Instant.parse("2026-05-15T14:02:11Z"), "{}");

        when(eventService.getEvent("evt-001")).thenReturn(java.util.Optional.of(mockEvent));

        mockMvc.perform(get("/events/evt-001"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.eventId").value("evt-001"));
    }

    @Test
    public void testGetEventNotFound() throws Exception {
        when(eventService.getEvent("evt-999")).thenReturn(java.util.Optional.empty());

        mockMvc.perform(get("/events/evt-999"))
                .andExpect(status().isNotFound());
    }

    @Test
    public void testListEventsByAccount() throws Exception {
        Event event1 = new Event("evt-001", "acct-123", "CREDIT", 
                java.math.BigDecimal.valueOf(150.00), "USD", 
                Instant.parse("2026-05-15T14:02:11Z"), "{}");
        
        Event event2 = new Event("evt-002", "acct-123", "DEBIT", 
                java.math.BigDecimal.valueOf(50.00), "USD", 
                Instant.parse("2026-05-16T14:02:11Z"), "{}");

        when(eventService.getEventsByAccount("acct-123"))
                .thenReturn(java.util.Arrays.asList(event1, event2));

        mockMvc.perform(get("/events?account=acct-123"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.length()").value(2));
    }
}
