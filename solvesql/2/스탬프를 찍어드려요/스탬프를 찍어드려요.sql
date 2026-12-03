select stamp, count(stamp) as count_bill
from (
  select 
    case when total_bill >= 25 then 2 
    when total_bill >= 15 then 1 
    else 0 end as stamp 
  from tips 
) as tmp 
group by stamp 
order by stamp 