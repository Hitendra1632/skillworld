# Plans after

Plans below were taken on the safe copy shop_copy, with the indexes built there. Costs are planner estimates, not timings.

## Q1 (from: safe copy, with indexes)
```
Limit  (cost=61.31..61.35 rows=15 width=23)
  ->  Sort  (cost=61.31..61.35 rows=15 width=23)
        Sort Key: created_at DESC, id DESC
        ->  Bitmap Heap Scan on orders  (cost=4.54..61.02 rows=15 width=23)
              Recheck Cond: (customer_id = 4242)
              ->  Bitmap Index Scan on orders_customer_created_idx  (cost=0.00..4.54 rows=15 width=0)
                    Index Cond: (customer_id = 4242)
```

## Q2 (from: safe copy, with indexes)
```
Aggregate  (cost=1065.67..1065.68 rows=1 width=40)
  ->  Bitmap Heap Scan on orders  (cost=12.67..1063.60 rows=414 width=6)
        Recheck Cond: ((created_at >= '2026-03-15 00:00:00'::timestamp without time zone) AND (created_at < '2026-03-16 00:00:00'::timestamp without time zone))
        ->  Bitmap Index Scan on orders_created_at_idx  (cost=0.00..12.56 rows=414 width=0)
              Index Cond: ((created_at >= '2026-03-15 00:00:00'::timestamp without time zone) AND (created_at < '2026-03-16 00:00:00'::timestamp without time zone))
```

## Q3 (from: safe copy, with indexes)
```
GroupAggregate  (cost=6222.11..6229.80 rows=200 width=33)
  Group Key: c.id
  ->  Sort  (cost=6222.11..6224.01 rows=758 width=29)
        Sort Key: c.id
        ->  Hash Right Join  (cost=30.79..6185.86 rows=758 width=29)
              Hash Cond: (o.customer_id = c.id)
              ->  Seq Scan on orders o  (cost=0.00..5956.00 rows=75820 width=8)
                    Filter: (status = 'refunded'::text)
              ->  Hash  (cost=28.29..28.29 rows=200 width=25)
                    ->  Index Scan using customers_pkey on customers c  (cost=0.29..28.29 rows=200 width=25)
                          Index Cond: (id <= 600)
                          Filter: (country = 'IN'::text)
```

## Results check (full result of each query, ordered)

| Query | old on live: hash, rows | new on live | new on copy | Same |
|---|---|---|---|---|
| Q1 | df9da203180e72a7, 17 | df9da203180e72a7, 17 | df9da203180e72a7, 17 | yes |
| Q2 | 4f471ab16a339439, 1 | 4f471ab16a339439, 1 | 4f471ab16a339439, 1 | yes |
| Q3 | eddce7b9cb7e9857, 200 | eddce7b9cb7e9857, 200 | eddce7b9cb7e9857, 200 | yes |

## Statements run on the live database (by the check step)
```
select indexname from pg_indexes where schemaname='public' order by 1
select id, total, status from orders where customer_id = 4242 order by created_at desc, id desc limit 20
select count(*), sum(total) from orders where created_at >= timestamp '2026-03-15' and created_at < timestamp '2026-03-16'
select c.id, c.email, count(o.id) as refunds from customers c left join orders o on o.customer_id = c.id and o.status = 'refunded' where c.country = 'IN' and c.id <= 600 group by c.id, c.email order by c.id
```

Live indexes before and after this run are the same: customers_pkey, orders_pkey
