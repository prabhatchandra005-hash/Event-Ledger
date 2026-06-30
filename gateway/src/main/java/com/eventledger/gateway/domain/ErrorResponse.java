package com.eventledger.gateway.domain;

public class ErrorResponse {
    private String error;
    private String message;
    private Integer status;
    private String traceId;

    public ErrorResponse(String error, String message, Integer status, String traceId) {
        this.error = error;
        this.message = message;
        this.status = status;
        this.traceId = traceId;
    }

    public String getError() { return error; }
    public String getMessage() { return message; }
    public Integer getStatus() { return status; }
    public String getTraceId() { return traceId; }
}
