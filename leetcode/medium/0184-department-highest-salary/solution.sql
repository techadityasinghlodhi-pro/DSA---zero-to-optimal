# Write your MySQL query statement below
SELECT d.name AS Department, e.name AS Employee, e.Salary AS Salary FROM Employee AS e JOIN Department AS d ON e.departmentId=d.id
WHERE (e.Departmentid, e.salary) IN (SELECT Departmentid, MAX(Salary) FROM Employee GROUP BY Departmentid)