
-- Create the database
CREATE DATABASE IF NOT EXISTS campus_maintenance;

-- Select the database
USE campus_maintenance;

-- Create the maintenance requests table
CREATE TABLE IF NOT EXISTS maintenance_requests (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    location VARCHAR(100) NOT NULL,
    description VARCHAR(255) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'open'
);
