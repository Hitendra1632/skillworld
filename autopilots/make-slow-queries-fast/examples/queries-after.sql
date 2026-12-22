-- Q1 (no rewrite needed: the cause is a missing index)
select id, total, status from orders where customer_id = 4242 order by created_at desc, id desc limit 20;
-- Q2 (a range instead of date(), so an index on created_at can be used)
select count(*), sum(total) from orders where created_at >= timestamp '2026-03-15' and created_at < timestamp '2026-03-16';
-- Q3 (one grouped join instead of one subquery per customer; left join keeps customers with 0 refunds)
select c.id, c.email, count(o.id) as refunds from customers c left join orders o on o.customer_id = c.id and o.status = 'refunded' where c.country = 'IN' and c.id <= 600 group by c.id, c.email order by c.id;
