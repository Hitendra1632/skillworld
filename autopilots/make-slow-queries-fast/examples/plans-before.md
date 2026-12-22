# Plans before

Server: Postgres 14, live database shop_live, plain EXPLAIN (queries not run for the plan).
Existing indexes: customers_pkey, orders_pkey

## Q1 (from: live, read only)
```
Limit  (cost=5412.03..5413.07 rows=9 width=23)
  ->  Gather Merge  (cost=5412.03..5413.07 rows=9 width=23)
        Workers Planned: 1
        ->  Sort  (cost=4412.02..4412.05 rows=9 width=23)
              Sort Key: created_at DESC, id DESC
              ->  Parallel Seq Scan on orders  (cost=0.00..4411.88 rows=9 width=23)
                    Filter: (customer_id = 4242)
```

## Q2 (from: live, read only)
```
Finalize Aggregate  (cost=5857.59..5857.60 rows=1 width=40)
  ->  Gather  (cost=5857.47..5857.58 rows=1 width=40)
        Workers Planned: 1
        ->  Partial Aggregate  (cost=4857.47..4857.48 rows=1 width=40)
              ->  Parallel Seq Scan on orders  (cost=0.00..4853.06 rows=882 width=6)
                    Filter: (date(created_at) = '2026-03-15'::date)
```

## Q3 (from: live, read only)
```
Index Scan using customers_pkey on customers c  (cost=0.29..1341232.29 rows=200 width=33)
  Index Cond: (id <= 600)
  Filter: (country = 'IN'::text)
  SubPlan 1
    ->  Aggregate  (cost=6706.01..6706.02 rows=1 width=8)
          ->  Seq Scan on orders o  (cost=0.00..6706.00 rows=4 width=0)
                Filter: ((customer_id = c.id) AND (status = 'refunded'::text))
```

## Statements run on the live database (by the before step)
```
select indexname from pg_indexes where schemaname='public' order by 1
explain select id, total, status from orders where customer_id = 4242 order by created_at desc, id desc limit 20
explain select count(*), sum(total) from orders where date(created_at) = date '2026-03-15'
explain select c.id, c.email, (select count(*) from orders o where o.customer_id = c.id and o.status = 'refunded') as refunds from customers c where c.country = 'IN' and c.id <= 600 order by c.id
select id, total, status from orders where customer_id = 4242 order by created_at desc, id desc limit 20
select count(*), sum(total) from orders where date(created_at) = date '2026-03-15'
select c.id, c.email, (select count(*) from orders o where o.customer_id = c.id and o.status = 'refunded') as refunds from customers c where c.country = 'IN' and c.id <= 600 order by c.id
```
