@echo off
setlocal enabledelayedexpansion

cd /d C:\Users\prabh\IdeaProjects\Test

echo ==========================================
echo Creating Event Ledger Project Structure
echo ==========================================
echo.

REM Create all directories
echo Creating directory structure...
mkdir gateway\src\main\java\com\eventledger\gateway\domain 2>nul
mkdir gateway\src\main\java\com\eventledger\gateway\service 2>nul
mkdir gateway\src\main\java\com\eventledger\gateway\controller 2>nul
mkdir gateway\src\main\resources 2>nul
mkdir gateway\src\test\java\com\eventledger\gateway 2>nul

mkdir account-service\src\main\java\com\eventledger\account\domain 2>nul
mkdir account-service\src\main\java\com\eventledger\account\service 2>nul
mkdir account-service\src\main\java\com\eventledger\account\controller 2>nul
mkdir account-service\src\main\resources 2>nul
mkdir account-service\src\test\java\com\eventledger\account 2>nul

echo Directories created!
echo.
echo Creating Java source files...
echo.

REM ===== GATEWAY DOMAIN FILES =====

echo Creating gateway\src\main\java\com\eventledger\gateway\domain\Event.java
(
echo package com.eventledger.gateway.domain;
echo.
echo import jakarta.persistence.*;
echo import java.math.BigDecimal;
echo import java.time.Instant;
echo.
echo @Entity
echo @Table(name = "events"^)
echo public class Event {
echo     @Id
echo     private String eventId;
echo     private String accountId;
echo     private String type;
echo     private BigDecimal amount;
echo     private String currency;
echo     private Instant eventTimestamp;
echo     private Instant recordedAt;
echo     
echo     @Column(columnDefinition = "LONGTEXT"^)
echo     private String metadata;
echo.
echo     public Event(^) {}
echo.
echo     public Event(String eventId, String accountId, String type, BigDecimal amount,
echo                  String currency, Instant eventTimestamp, String metadata^) {
echo         this.eventId = eventId;
echo         this.accountId = accountId;
echo         this.type = type;
echo         this.amount = amount;
echo         this.currency = currency;
echo         this.eventTimestamp = eventTimestamp;
echo         this.metadata = metadata;
echo         this.recordedAt = Instant.now(^);
echo     }
echo.
echo     public String getEventId(^) { return eventId; }
echo     public void setEventId(String eventId^) { this.eventId = eventId; }
echo     public String getAccountId(^) { return accountId; }
echo     public void setAccountId(String accountId^) { this.accountId = accountId; }
echo     public String getType(^) { return type; }
echo     public void setType(String type^) { this.type = type; }
echo     public BigDecimal getAmount(^) { return amount; }
echo     public void setAmount(BigDecimal amount^) { this.amount = amount; }
echo     public String getCurrency(^) { return currency; }
echo     public void setCurrency(String currency^) { this.currency = currency; }
echo     public Instant getEventTimestamp(^) { return eventTimestamp; }
echo     public void setEventTimestamp(Instant eventTimestamp^) { this.eventTimestamp = eventTimestamp; }
echo     public Instant getRecordedAt(^) { return recordedAt; }
echo     public void setRecordedAt(Instant recordedAt^) { this.recordedAt = recordedAt; }
echo     public String getMetadata(^) { return metadata; }
echo     public void setMetadata(String metadata^) { this.metadata = metadata; }
echo }
) > "gateway\src\main\java\com\eventledger\gateway\domain\Event.java"

echo File created: Event.java

) > create_project.log 2>&1

echo.
echo ==========================================
echo Use Visual Studio Code or a text editor to complete the file generation.
echo Or run: mvn archetype:generate to auto-scaffold the project.
echo ==========================================
pause
