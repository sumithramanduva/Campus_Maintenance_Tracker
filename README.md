<<<<<<< HEAD
# Campus Maintenance Tracker API

## 1. Project Overview
The Campus Maintenance Tracker is a REST API developed using Python Flask and MySQL. It helps students report campus maintenance issues and allows staff to track and update complaint statuses.

## 2. Technologies Used
- Python
- Flask
- MySQL
- MySQL Connector
- Postman
- VS Code

## 3. Main Features
- Create maintenance requests.
- Retrieve all maintenance requests.
- Filter requests based on status.
- Update maintenance request status.
- Store complaint details in MySQL.

## 4. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/test-db` | Test MySQL connection |
| POST | `/requests` | Create a request |
| GET | `/requests` | Retrieve all requests |
| GET | `/requests?status=open` | Filter requests |
| PATCH | `/requests/<request_id>/status` | Update request status |

## 5. Allowed Statuses
- open
- in_progress
- resolved

## 6. Database Details
Database: `campus_maintenance`

Table: `maintenance_requests`

Fields:
- request_id
- location
- description
- status

## 7. How to Run

1. Install Python.
2. Install Flask and MySQL Connector.
3. Create the MySQL database and table.
4. Configure MySQL credentials in `app.py`.
5. Run the application:

```bash
python app.py
```

6. Test the API endpoints using Postman.

## 8. Testing
All main API operations were tested successfully using Postman. MySQL records were also verified directly using SQL queries.

## 9. Project Outcome
Successfully developed and tested a Flask REST API integrated with MySQL for managing campus maintenance requests.
=======
# Campus_Maintenance_Tracker
>>>>>>> 27ed021d39e5def174ed15ebbfab988ae88e6d3d
