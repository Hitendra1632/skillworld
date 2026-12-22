-- NOT APPLIED to the live database. Run it yourself, outside a transaction (CONCURRENTLY requires that).
-- Write cost: each index makes inserts and updates on orders a little slower and takes disk space.

-- helps Q1 (Q3 does not use it in the plan we took; its gain comes from the rewrite)
create index concurrently if not exists orders_customer_created_idx on orders (customer_id, created_at desc, id desc);
-- rollback: drop index concurrently if exists orders_customer_created_idx;

-- helps Q2
create index concurrently if not exists orders_created_at_idx on orders (created_at);
-- rollback: drop index concurrently if exists orders_created_at_idx;
