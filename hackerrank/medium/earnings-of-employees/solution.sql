SELECT MAX(months*salary), count(*) FROM Employee WHERE months*salary = (SELECT MAX(months*salary) FROM Employee)
