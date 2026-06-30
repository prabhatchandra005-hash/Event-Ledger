package com.eventledger.gateway.controller;

import com.eventledger.gateway.domain.Event;
import com.eventledger.gateway.domain.EventRequest;
import com.eventledger.gateway.domain.ErrorResponse;
import com.eventledger.gateway.service.EventService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

@RestController
@CrossOrigin(origins = "*")
public class EventController {
    private static final Logger logger = LoggerFactory.getLogger(EventController.class);

    @Autowired
    private EventService eventService;

    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("{\"status\": \"UP\", \"service\": \"gateway\"}");
    }

    @PostMapping("/events")
    public ResponseEntity<?> submitEvent(@RequestBody EventRequest request) {
        String traceId = UUID.randomUUID().toString();
        logger.info("Received event submission: traceId={}, eventId={}", traceId, request.getEventId());

        try {
            Event event = eventService.submitEvent(request, traceId);
            
            if (event.getRecordedAt().toEpochMilli() < System.currentTimeMillis() - 1000) {
                return ResponseEntity.status(HttpStatus.CONFLICT).body(event);
            }
            
            return ResponseEntity.status(HttpStatus.CREATED).body(event);
        } catch (IllegalArgumentException e) {
            logger.warn("Validation error: {}", e.getMessage());
            return ResponseEntity.status(HttpStatus.BAD_REQUEST)
                .body(new ErrorResponse("VALIDATION_ERROR", e.getMessage(), 400, UUID.randomUUID().toString()));
        } catch (RuntimeException e) {
            if (e.getMessage().contains("unavailable")) {
                logger.error("Account Service unavailable: {}", e.getMessage());
                return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE)
                    .body(new ErrorResponse("SERVICE_UNAVAILABLE", e.getMessage(), 503, UUID.randomUUID().toString()));
            }
            logger.error("Error processing event", e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                .body(new ErrorResponse("INTERNAL_ERROR", e.getMessage(), 500, UUID.randomUUID().toString()));
        }
    }

    @GetMapping("/events/{id}")
    public ResponseEntity<?> getEvent(@PathVariable String id) {
        Optional<Event> event = eventService.getEvent(id);
        if (event.isPresent()) {
            return ResponseEntity.ok(event.get());
        }
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
            .body(new ErrorResponse("NOT_FOUND", "Event not found", 404, UUID.randomUUID().toString()));
    }

    @GetMapping("/events")
    public ResponseEntity<List<Event>> listEventsByAccount(@RequestParam String account) {
        logger.info("Listing events for account: {}", account);
        List<Event> events = eventService.getEventsByAccount(account);
        return ResponseEntity.ok(events);
    }
}
