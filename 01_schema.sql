-- Amazon Supply Chain Integration Data Analysis Project
-- MySQL Database Schema
-- Run: mysql -u root -p < 01_schema.sql

DROP DATABASE IF EXISTS amazon_supply_chain_analytics;
CREATE DATABASE amazon_supply_chain_analytics;
USE amazon_supply_chain_analytics;

CREATE TABLE suppliers (
    supplier_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_code VARCHAR(20) NOT NULL UNIQUE,
    supplier_type ENUM('Manufacturer','Distributor','Logistics Partner','Third-party Seller','Technology Partner') NOT NULL,
    region ENUM('North America','Europe','Asia Pacific','Middle East','Latin America') NOT NULL,
    years_with_amazon ENUM('Less than 1 year','1-3 years','4-6 years','7+ years') NOT NULL,
    company_size ENUM('Small','Medium','Large') NOT NULL
);

CREATE TABLE survey_responses (
    response_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_id INT NOT NULL,
    response_date DATE NOT NULL,

    -- Independent variables: Likert scale 1-5
    vertical_integration TINYINT NOT NULL CHECK (vertical_integration BETWEEN 1 AND 5),
    technology_adoption TINYINT NOT NULL CHECK (technology_adoption BETWEEN 1 AND 5),
    supplier_collaboration TINYINT NOT NULL CHECK (supplier_collaboration BETWEEN 1 AND 5),
    inventory_management TINYINT NOT NULL CHECK (inventory_management BETWEEN 1 AND 5),
    logistics_optimization TINYINT NOT NULL CHECK (logistics_optimization BETWEEN 1 AND 5),
    global_sourcing_strategy TINYINT NOT NULL CHECK (global_sourcing_strategy BETWEEN 1 AND 5),

    -- Hindering factors: Likert scale 1-5
    transportation_disruptions TINYINT NOT NULL CHECK (transportation_disruptions BETWEEN 1 AND 5),
    high_freight_costs TINYINT NOT NULL CHECK (high_freight_costs BETWEEN 1 AND 5),
    last_mile_delivery_demand TINYINT NOT NULL CHECK (last_mile_delivery_demand BETWEEN 1 AND 5),

    -- Dependent variables: Likert scale 1-5
    operational_efficiency TINYINT NOT NULL CHECK (operational_efficiency BETWEEN 1 AND 5),
    customer_satisfaction TINYINT NOT NULL CHECK (customer_satisfaction BETWEEN 1 AND 5),

    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
);

CREATE TABLE analysis_results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    analysis_type VARCHAR(50) NOT NULL,
    dependent_variable VARCHAR(100),
    independent_variable VARCHAR(100),
    coefficient DECIMAL(10,4),
    p_value DECIMAL(10,6),
    interpretation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE VIEW vw_analysis_dataset AS
SELECT
    sr.response_id,
    s.supplier_code,
    s.supplier_type,
    s.region,
    s.years_with_amazon,
    s.company_size,
    sr.vertical_integration,
    sr.technology_adoption,
    sr.supplier_collaboration,
    sr.inventory_management,
    sr.logistics_optimization,
    sr.global_sourcing_strategy,
    sr.transportation_disruptions,
    sr.high_freight_costs,
    sr.last_mile_delivery_demand,
    sr.operational_efficiency,
    sr.customer_satisfaction
FROM survey_responses sr
JOIN suppliers s ON sr.supplier_id = s.supplier_id;
