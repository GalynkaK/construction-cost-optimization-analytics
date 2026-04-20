
#difference between the planned budget and actual expenses
SELECT 
    p.project_name,
    p.budget AS planned_budget,
    ROUND(SUM(ac.quantity * ac.unit_price), 2) AS actual_cost,
    ROUND(SUM(ac.quantity * ac.unit_price) - p.budget, 2) AS cost_variance,
    ROUND(
        (SUM(ac.quantity * ac.unit_price) - p.budget) / p.budget * 100,
        2
    ) AS cost_variance_percent
FROM Project p
LEFT JOIN Actual_Costs ac 
    ON p.project_id = ac.project_id
GROUP BY p.project_id, p.project_name, p.budget
ORDER BY cost_variance DESC;


#variance between planned and actual costs for each material
SELECT
    p.project_name,
    e.material,
    ROUND(SUM(e.planned_quantity * e.planned_unit_price), 2) AS planned_cost,
    ROUND(SUM(ac.quantity * ac.unit_price), 2) AS actual_cost,
    ROUND(
        SUM(ac.quantity * ac.unit_price) -
        SUM(e.planned_quantity * e.planned_unit_price),
        2
    ) AS variance
FROM Estimate e
JOIN Project p 
    ON e.project_id = p.project_id
LEFT JOIN Actual_Costs ac
    ON e.project_id = ac.project_id
    AND e.material = ac.material
GROUP BY p.project_name, e.material
ORDER BY variance DESC;


#average unit price for each material across all projects
SELECT
    material,
    supplier,
    ROUND(AVG(unit_price), 2) AS avg_price
FROM Actual_Costs
GROUP BY material, supplier
ORDER BY avg_price DESC;


#delay in project phases by comparing planned and actual timelines
SELECT
    p.project_name,
    t.phase,
    t.contractor,
    DATEDIFF(t.actual_end, t.planned_end) AS delay_days
FROM Timeline t
JOIN Project p 
    ON t.project_id = p.project_id
ORDER BY delay_days DESC;

SELECT
    DATE_FORMAT(ac.purchase_date, '%Y-%m') AS period,
    SUM(ac.quantity * ac.unit_price) AS actual_cost
FROM Actual_Costs ac
GROUP BY DATE_FORMAT(ac.purchase_date, '%Y-%m')
ORDER BY period;


#cumulative actual costs over time
SELECT
    period,
    SUM(actual_cost) OVER (ORDER BY period) AS cumulative_actual_cost
FROM (
    SELECT
        DATE_FORMAT(purchase_date, '%Y-%m') AS period,
        SUM(quantity * unit_price) AS actual_cost
    FROM Actual_Costs
    GROUP BY DATE_FORMAT(purchase_date, '%Y-%m')
) t;