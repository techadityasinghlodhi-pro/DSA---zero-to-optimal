SELECT Class
FROM Courses
GROUP BY class
Having count(class)>=5
