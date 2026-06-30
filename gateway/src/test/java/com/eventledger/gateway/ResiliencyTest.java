package com.eventledger.gateway;

import com.eventledger.gateway.domain.EventRequest;
import com.eventledger.gateway.service.EventService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
public class ResiliencyTest {

    @Autowired
    private EventService eventService;

    @Test
    public void testValidEventRequirements() {
        EventRequest validRequest = new EventRequest();
        validRequest.setEventId("evt-001");
        validRequest.setAccountId("acct-123");
        validRequest.setType("CREDIT");
        validRequest.setAmount(100.0);
        validRequest.setCurrency("USD");
        validRequest.setEventTimestamp("2026-05-15T14:02:11Z");

        assertDoesNotThrow(() -> {
            eventService.submitEvent(validRequest, "trace-001");
        });
    }

    @Test
    public void testMissingEventId() {
        EventRequest request = new EventRequest();
        request.setAccountId("acct-123");
        request.setType("CREDIT");
        request.setAmount(100.0);
        request.setCurrency("USD");
        request.setEventTimestamp("2026-05-15T14:02:11Z");

        assertThrows(IllegalArgumentException.class, () -> {
            eventService.submitEvent(request, "trace-001");
        });
    }

    @Test
    public void testMissingAccountId() {
        EventRequest request = new EventRequest();
        request.setEventId("evt-001");
        request.setType("CREDIT");
        request.setAmount(100.0);
        request.setCurrency("USD");
        request.setEventTimestamp("2026-05-15T14:02:11Z");

        assertThrows(IllegalArgumentException.class, () -> {
            eventService.submitEvent(request, "trace-001");
        });
    }

    @Test
    public void testInvalidEventType() {
        EventRequest request = new EventRequest();
        request.setEventId("evt-001");
        request.setAccountId("acct-123");
        request.setType("TRANSFER");
        request.setAmount(100.0);
        request.setCurrency("USD");
        request.setEventTimestamp("2026-05-15T14:02:11Z");

        assertThrows(IllegalArgumentException.class, () -> {
            eventService.submitEvent(request, "trace-001");
        });
    }

    @Test
    public void testZeroAmount() {
        EventRequest request = new EventRequest();
        request.setEventId("evt-001");
        request.setAccountId("acct-123");
        request.setType("CREDIT");
        request.setAmount(0.0);
        request.setCurrency("USD");
        request.setEventTimestamp("2026-05-15T14:02:11Z");

        assertThrows(IllegalArgumentException.class, () -> {
            eventService.submitEvent(request, "trace-001");
        });
    }

    @Test
    public void testInvalidTimestamp() {
        EventRequest request = new EventRequest();
        request.setEventId("evt-001");
        request.setAccountId("acct-123");
        request.setType("CREDIT");
        request.setAmount(100.0);
        request.setCurrency("USD");
        request.setEventTimestamp("invalid-timestamp");

        assertThrows(IllegalArgumentException.class, () -> {
            eventService.submitEvent(request, "trace-001");
        });
    }
}
