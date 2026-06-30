package com.eventledger.account.domain;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;
import java.util.List;

@Repository
public interface TransactionRepository extends JpaRepository<Transaction, String> {
    @Query("SELECT t FROM Transaction t WHERE t.accountId = ?1 ORDER BY t.eventTimestamp ASC")
    List<Transaction> findByAccountIdOrderByTimestamp(String accountId);
}
