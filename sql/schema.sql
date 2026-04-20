CREATE TABLE Project (
    project_id INT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    location VARCHAR(100) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    budget DECIMAL(15, 2) NOT NULL CHECK (budget >= 0)
);

CREATE TABLE Estimate (
    estimate_id INT PRIMARY KEY,
    project_id INT NOT NULL,
    material VARCHAR(100) NOT NULL,
    planned_cost DECIMAL(12, 2) NOT NULL CHECK (planned_cost >= 0),
    planned_unit_price DECIMAL(12, 2) NOT NULL CHECK (planned_unit_price >= 0),
    FOREIGN KEY (project_id) REFERENCES Project(project_id)
);

CREATE TABLE Actual_Costs (
    cost_id INT PRIMARY KEY,
    project_id INT NOT NULL,
    material VARCHAR(100) NOT NULL,
    supplier VARCHAR(100) NOT NULL,
    purchase_date DATE NOT NULL,
    quantity DECIMAL(12, 2) NOT NULL CHECK (quantity >= 0),
    unit_price DECIMAL(12, 2) NOT NULL CHECK (unit_price >= 0),
    FOREIGN KEY (project_id) REFERENCES Project(project_id)
);

CREATE TABLE Timeline (
    timeline_id INT PRIMARY KEY,
    project_id INT NOT NULL,
    phase VARCHAR(100) NOT NULL,
    contractor VARCHAR(100) NOT NULL,
    planned_start DATE NOT NULL,
    actual_start DATE,
    planned_end DATE NOT NULL,
    actual_end DATE,
    FOREIGN KEY (project_id) REFERENCES Project(project_id)
);