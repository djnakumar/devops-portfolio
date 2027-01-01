//creating table & putting data into it

CREATE TABLE employee (id INTEGER, name TEXT, dept TEXT, salary INTEGER);
INSERT INTO employee VALUES (1,'Asha','IT',60000),(2,'Ravi','IT',45000),(3,'Meena','HR',40000),(4,'Kiran','Ops',55000),(5,'Sara','IT',70000);


//Step 1: the five aggregate functions on the whole table

SELECT COUNT(*) AS total, AVG(salary) AS avg_sal, SUM(salary) AS sum_sal, MIN(salary) AS min_sal, MAX(salary) AS max_sal FROM employee;

output: 5 | 54000 | 270000 | 40000 | 70000.

//Step 2: per department with GROUP BY

SELECT dept, COUNT(*) AS total, AVG(salary) AS avg_sal, SUM(salary) AS sum_sal, MIN(salary) AS min_sal, MAX(salary) AS max_sal
FROM employee
GROUP BY dept;

output: Expected:

dept	total	avg_sal	sum_sal	min_sal	max_sal
HR	1	40000	40000	40000	40000
IT	3	58333.33	175000	45000	70000
Ops	1	55000	55000	55000	55000

Wrap the average as ROUND(AVG(salary), 0) to get 58333

//Step 3: HAVING (filter groups after grouping)

SELECT dept, COUNT(*) AS total FROM employee GROUP BY dept HAVING COUNT(*) > 1;
SELECT dept, AVG(salary) AS avg_sal FROM employee GROUP BY dept HAVING AVG(salary) > 50000;
SELECT dept, SUM(salary) AS sum_sal FROM employee GROUP BY dept ORDER BY sum_sal DESC LIMIT 1;

output:the first returns only IT | 3. The second returns IT | 58333.33 and Ops | 55000. The third returns IT | 175000.

//Step 4: WHERE vs HAVING (favour to q&a)

SELECT dept, AVG(salary) AS avg_sal FROM employee WHERE salary > 42000 GROUP BY dept;

output:WHERE removes rows before grouping (Meena at 40000 is dropped, so HR disappears). HAVING removes groups after grouping. Compare this with the HAVING queries above.

/// Q&A
1. WHERE vs HAVING?
2. Why does a column in SELECT need to be in GROUP BY or inside an aggregate function?
3. What does COUNT(*) count compared with COUNT(column)? (COUNT(column) skips NULLs)



------------------------------------------------------


// need to answer the below quiries for completion of exercise

The average salary of the IT department only.
Each department's highest salary, with the department name.
Departments whose total salary is above 50000.
The number of employees earning more than 50000.
The department with the lowest average salary.

below expected output in passed the correct quiries!
Answers: 1) 58333.33 2) HR 40000, IT 70000, Ops 55000 3) IT and Ops 4) 3 5) HR.