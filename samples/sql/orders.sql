-- Orders schema and a few reports
CREATE TABLE customers (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(255) UNIQUE,
    created_at  TIMESTAMP DEFAULT NOW()
);

CREATE TABLE orders (
    id           SERIAL PRIMARY KEY,
    customer_id  INT REFERENCES customers (id) ON DELETE CASCADE,
    total        NUMERIC(10, 2) CHECK (total >= 0),
    status       TEXT DEFAULT 'pending',
    placed_at    TIMESTAMP NOT NULL
);

CREATE INDEX idx_orders_customer ON orders (customer_id);

-- Top customers in the last 90 days
WITH recent AS (
    SELECT customer_id, SUM(total) AS spent, COUNT(*) AS order_count
    FROM orders
    WHERE placed_at > NOW() - INTERVAL '90 days'
      AND status <> 'cancelled'
    GROUP BY customer_id
)
SELECT c.name,
       r.spent,
       r.order_count,
       RANK() OVER (ORDER BY r.spent DESC) AS spend_rank
FROM recent r
JOIN customers c ON c.id = r.customer_id
WHERE r.spent > 100
ORDER BY spend_rank
LIMIT 10;

-- Mark old pending orders as stale
UPDATE orders
SET status = 'stale'
WHERE status = 'pending'
  AND placed_at < NOW() - INTERVAL '30 days';
