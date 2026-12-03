select customer_id
from records
where year(order_date) = 2020 and month(order_date) = 12 
group by customer_id
having sum(sales) >= 1000 