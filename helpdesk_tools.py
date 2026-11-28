from database import get_connection


def check_laptop_details(employee_id: str) -> dict:
    """Tool 1: Check laptop details for an employee."""

    employee_id = (employee_id or "").upper().strip()

    if not employee_id:
        return {"success": False, "message": "Employee ID is required."}

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT employee_id, employee_name, department, laptop_brand,
               laptop_model, serial_number, laptop_status
        FROM employees
        WHERE employee_id = ?
    """, (employee_id,))

    employee = cursor.fetchone()
    connection.close()

    if employee is None:
        return {"success": False, "message": f"No employee found with ID {employee_id}."}

    return {
        "success": True,
        "employee_id": employee["employee_id"],
        "employee_name": employee["employee_name"],
        "department": employee["department"],
        "laptop_brand": employee["laptop_brand"],
        "laptop_model": employee["laptop_model"],
        "serial_number": employee["serial_number"],
        "laptop_status": employee["laptop_status"],
    }


def create_support_ticket(
    employee_id: str,
    issue_description: str,
    priority: str = "Medium",
) -> dict:
    """Tool 2: Create a new support ticket."""

    employee_id = (employee_id or "").upper().strip()
    issue_description = (issue_description or "").strip()
    priority = (priority or "Medium").strip().capitalize()

    if not employee_id or not issue_description:
        return {"success": False, "message": "Employee ID and issue description are required."}

    if priority not in ["Low", "Medium", "High"]:
        return {"success": False, "message": "Priority must be Low, Medium, or High."}

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT employee_id FROM employees WHERE employee_id = ?", (employee_id,))
    employee = cursor.fetchone()

    if employee is None:
        connection.close()
        return {"success": False, "message": f"Employee {employee_id} does not exist."}

    cursor.execute("""
        INSERT INTO support_tickets (employee_id, issue_description, priority, status)
        VALUES (?, ?, ?, 'Open')
    """, (employee_id, issue_description, priority))

    ticket_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return {
        "success": True,
        "ticket_id": ticket_id,
        "employee_id": employee_id,
        "issue_description": issue_description,
        "priority": priority,
        "status": "Open",
        "message": f"Support ticket #{ticket_id} created successfully.",
    }


def check_ticket_status(ticket_id: int) -> dict:
    """Tool 3: Check the status of an existing support ticket."""

    try:
        ticket_id = int(ticket_id)
    except (TypeError, ValueError):
        return {"success": False, "message": "Please provide a valid numeric ticket ID."}

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT t.ticket_id, t.employee_id, e.employee_name,
               t.issue_description, t.priority, t.status, t.created_at
        FROM support_tickets t
        JOIN employees e ON t.employee_id = e.employee_id
        WHERE t.ticket_id = ?
    """, (ticket_id,))

    ticket = cursor.fetchone()
    connection.close()

    if ticket is None:
        return {"success": False, "message": f"No ticket found with ID {ticket_id}."}

    return {
        "success": True,
        "ticket_id": ticket["ticket_id"],
        "employee_id": ticket["employee_id"],
        "employee_name": ticket["employee_name"],
        "issue_description": ticket["issue_description"],
        "priority": ticket["priority"],
        "status": ticket["status"],
        "created_at": ticket["created_at"],
    }
