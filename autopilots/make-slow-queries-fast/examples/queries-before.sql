-- Q1
select id, total, status from orders where customer_id = 4242 order by created_at desc, id desc limit 20;
-- Q2
select count(*), sum(total) from orders where date(created_at) = date '2026-03-15';
-- Q3
select c.id, c.email, (select count(*) from orders o where o.customer_id = c.id and o.status = 'refunded') as refunds from customers c where c.country = 'IN' and c.id <= 600 order by c.id;
