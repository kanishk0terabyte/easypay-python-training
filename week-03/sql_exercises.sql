

USE company_db;


-- 1. CREATE (INSERT Records)


INSERT INTO departments (dept_name, location) VALUES
('Engineering', 'Bengaluru'),
('Data & AI', 'Pune'),
('Human Resources', 'Mumbai'),
('Marketing', 'Delhi'),
('Research', 'Hyderabad'); -- Department with no employees yet (useful for LEFT JOIN)

INSERT INTO employees (name, email, role, salary, hire_date, dept_id) VALUES
('Aarav Mehta', 'aarav.mehta@company.com', 'Backend Developer', 75000.00, '2025-01-15', 1),
('Priya Nair', 'priya.nair@company.com', 'Senior Python Developer', 95000.00, '2024-06-10', 1),
('Rohan Verma', 'rohan.verma@company.com', 'ML Engineer', 105000.00, '2024-09-01', 2),
('Sneha Kulkarni', 'sneha.k@company.com', 'Data Analyst', 68000.00, '2025-03-20', 2),
('Kabir Sharma', 'kabir.s@company.com', 'HR Executive', 52000.00, '2025-02-05', 3),
('Ananya Joshi', 'ananya.j@company.com', 'Digital Marketer', 60000.00, '2025-05-12', 4),
('Dev Patel', 'dev.patel@company.com', 'DevOps Engineer', 88000.00, '2024-11-18', 1),
('Neha Gupta', 'neha.gupta@company.com', 'Trainee', 40000.00, '2026-01-05', NULL); -- Unassigned dept


-- 2. READ (SELECT, WHERE, LIKE, ORDER BY)


-- Fetch all employees
SELECT * FROM employees;

-- Filter employees with salary greater than 70,000 sorted highest first
SELECT emp_id, name, role, salary
FROM employees
WHERE salary > 70000
ORDER BY salary DESC;

-- Search employees whose role contains 'Developer' or 'Engineer'
SELECT name, role, salary
FROM employees
WHERE role LIKE '%Developer%' OR role LIKE '%Engineer%';

-- Top 3 highest-paid employees
SELECT name, role, salary
FROM employees
ORDER BY salary DESC
LIMIT 3;


-- 3. UPDATE Records (Using PK to avoid Safe Update errors)


-- Give Aarav (emp_id = 1) a 10% salary raise
UPDATE employees
SET salary = salary * 1.10
WHERE emp_id = 1;

-- Assign Neha (emp_id = 8) to Data & AI department (dept_id = 2)
UPDATE employees
SET dept_id = 2, role = 'Junior Data Analyst'
WHERE emp_id = 8;


-- 4. DELETE Records


-- Delete a specific employee record (emp_id = 6)
DELETE FROM employees
WHERE emp_id = 6;

-- 5. JOINS (INNER, LEFT, RIGHT)


-- INNER JOIN: Employees along with their department details
SELECT e.emp_id, e.name, e.role, e.salary, d.dept_name, d.location
FROM employees e
INNER JOIN departments d ON e.dept_id = d.dept_id;

-- LEFT JOIN: All departments and their employees (includes 'Research' with NULL employee)
SELECT d.dept_name, d.location, e.name AS employee_name, e.role
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id;

-- RIGHT JOIN: All employees and their department (even if dept_id is NULL)
SELECT e.name, e.role, d.dept_name
FROM departments d
RIGHT JOIN employees e ON d.dept_id = e.dept_id;

-- 6. AGGREGATE FUNCTIONS, GROUP BY & HAVING


-- Overall company salary stats
SELECT
    COUNT(*) AS total_employees,
    SUM(salary) AS total_payroll,
    ROUND(AVG(salary), 2) AS avg_salary,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary
FROM employees;

-- Department-wise employee count and average salary
SELECT
    d.dept_name,
    COUNT(e.emp_id) AS employee_count,
    ROUND(AVG(e.salary), 2) AS avg_salary,
    SUM(e.salary) AS dept_payroll
FROM departments d
LEFT JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY avg_salary DESC;

-- Departments where average salary is above 70,000 (HAVING filters grouped results)
SELECT
    d.dept_name,
    COUNT(e.emp_id) AS employee_count,
    ROUND(AVG(e.salary), 2) AS avg_salary
FROM departments d
INNER JOIN employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
HAVING AVG(e.salary) > 70000;
