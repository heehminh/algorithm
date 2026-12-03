select id
from points
where x = (select max(x) from points) or y = (select max(y) from points)
order by id