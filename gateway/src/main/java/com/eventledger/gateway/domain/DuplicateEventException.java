package com.eventledger.gateway.domain;

public class DuplicateEventException extends RuntimeException {
    private final Event originalEvent;

    public DuplicateEventException(Event originalEvent) {
        super("Duplicate event submission: " + originalEvent.getEventId());
        this.originalEvent = originalEvent;
    }

    public Event getOriginalEvent() {
        return originalEvent;
    }
}
