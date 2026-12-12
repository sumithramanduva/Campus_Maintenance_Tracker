
import mysql.connector
from flask import Flask, request, jsonify

app = Flask(__name__)

# Allowed maintenance request statuses
ALLOWED_STATUSES = ["open", "in_progress", "resolved"]


# 1. MySQL Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sumithra@#98",
        database="campus_maintenance"
    )


# 2. Home Route
@app.route("/")
def home():
    return "Campus Maintenance Tracker API is running!"


# 3. Test MySQL Connection
@app.route("/test-db")
def test_db():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({
            "message": "MySQL connected successfully!"
        }), 200

    except mysql.connector.Error as e:
        return jsonify({"error": str(e)}), 500


# 4. POST API - Create Maintenance Request
@app.route("/requests", methods=["POST"])
def create_request():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    location = data.get("location")
    description = data.get("description")

    if not isinstance(location, str) or not location.strip():
        return jsonify({"error": "Valid location is required"}), 400

    if len(location) > 100:
        return jsonify({"error": "Location must not exceed 100 characters"}), 400

    if not isinstance(description, str) or not description.strip():
        return jsonify({"error": "Valid description is required"}), 400

    if len(description) > 255:
        return jsonify({"error": "Description must not exceed 255 characters"}), 400

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
            INSERT INTO maintenance_requests (location, description)
            VALUES (%s, %s)
        """

        cursor.execute(query, (location.strip(), description.strip()))
        conn.commit()

        request_id = cursor.lastrowid

        cursor.execute(
            "SELECT * FROM maintenance_requests WHERE request_id = %s",
            (request_id,)
        )

        new_request = cursor.fetchone()

        return jsonify(new_request), 201

    except mysql.connector.Error:
        if conn and conn.is_connected():
            conn.rollback()
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


# 5. GET API - Get All Requests or Filter by Status
@app.route("/requests", methods=["GET"])
def get_requests():
    status = request.args.get("status")

    if status is not None and status not in ALLOWED_STATUSES:
        return jsonify({"error": "Invalid status"}), 400

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        if status:
            query = """
                SELECT * FROM maintenance_requests
                WHERE status = %s
                ORDER BY request_id
            """
            cursor.execute(query, (status,))
        else:
            query = """
                SELECT * FROM maintenance_requests
                ORDER BY request_id
            """
            cursor.execute(query)

        records = cursor.fetchall()

        return jsonify(records), 200

    except mysql.connector.Error:
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


# 6. PATCH API - Update Request Status
@app.route("/requests/<int:request_id>/status", methods=["PATCH"])
def update_status(request_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    status = data.get("status")

    if not isinstance(status, str) or status not in ALLOWED_STATUSES:
        return jsonify({
            "error": "Status must be open, in_progress, or resolved"
        }), 400

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM maintenance_requests WHERE request_id = %s",
            (request_id,)
        )

        existing_request = cursor.fetchone()

        if existing_request is None:
            return jsonify({"error": "Maintenance request not found"}), 404

        query = """
            UPDATE maintenance_requests
            SET status = %s
            WHERE request_id = %s
        """

        cursor.execute(query, (status, request_id))
        conn.commit()

        cursor.execute(
            "SELECT * FROM maintenance_requests WHERE request_id = %s",
            (request_id,)
        )

        updated_request = cursor.fetchone()

        return jsonify(updated_request), 200

    except mysql.connector.Error:
        if conn and conn.is_connected():
            conn.rollback()
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)
