import sqlite3
import logging
from datetime import datetime


logging.basicConfig(
    filename="employee_operations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class EmployeeDB:
    def __init__(self, db_name='employee.db'):
        """Initialize and connect to database."""
        try:
            self.conn = sqlite3.connect(db_name)
            self.cursor = self.conn.cursor()
            print("✅ Database connected successfully.")
            logging.info("Database connected successfully.")
        except Exception as e:
            logging.error(f"Database connection failed: {e}")
            print(f"❌ Database connection failed: {e}")

    # ---------- CREATE TABLE ----------
    def create_employee_table(self):
        """Create the employees table if not exists."""
        try:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER,
                    department TEXT
                )
            ''')
            self.conn.commit()
            print("✅ Employee table created successfully.")
            logging.info("Employee table created successfully.")
        except Exception as e:
            logging.error(f"Failed to create table: {e}")
            print(f"❌ Failed to create table: {e}")

    # ---------- INSERT ----------
    def insert_employee(self, name, age, department):
        """Insert a new employee record."""
        try:
            self.cursor.execute(
                '''INSERT INTO employees (name, age, department) VALUES (?, ?, ?)''',
                (name, age, department)
            )
            self.conn.commit()
            print(f"✅ Employee '{name}' inserted successfully.")
            logging.info(f"Employee '{name}' inserted successfully.")
        except Exception as e:
            logging.error(f"Failed to insert employee '{name}': {e}")
            print(f"❌ Failed to insert employee '{name}': {e}")

    # ---------- FETCH ----------
    def fetch_employees(self):
        """Fetch and display all employee records."""
        try:
            self.cursor.execute('SELECT * FROM employees')
            rows = self.cursor.fetchall()
            print("\n--- Employee Records ---")
            for row in rows:
                print(row)
            print("------------------------\n")
            logging.info("Fetched all employee records successfully.")
            return rows
        except Exception as e:
            logging.error(f"Failed to fetch employees: {e}")
            print(f"❌ Failed to fetch employees: {e}")

    # ---------- UPDATE ----------
    def update_employee(self, emp_id, name=None, age=None, department=None):
        """Update an employee record by ID."""
        try:
            updates = []
            params = []
            if name:
                updates.append("name = ?")
                params.append(name)
            if age:
                updates.append("age = ?")
                params.append(age)
            if department:
                updates.append("department = ?")
                params.append(department)
            
            if not updates:
                print("⚠️ No fields to update.")
                return

            params.append(emp_id)
            sql = f"UPDATE employees SET {', '.join(updates)} WHERE id = ?"
            self.cursor.execute(sql, tuple(params))
            self.conn.commit()
            
            print(f"✅ Employee ID {emp_id} updated successfully.")
            logging.info(f"Employee ID {emp_id} updated successfully.")
        except Exception as e:
            logging.error(f"Failed to update employee {emp_id}: {e}")
            print(f"❌ Failed to update employee {emp_id}: {e}")

    # ---------- DELETE ----------
    def delete_employee(self, emp_id):
        """Delete an employee record by ID."""
        try:
            self.cursor.execute('DELETE FROM employees WHERE id = ?', (emp_id,))
            self.conn.commit()
            print(f"✅ Employee ID {emp_id} deleted successfully.")
            logging.info(f"Employee ID {emp_id} deleted successfully.")
        except Exception as e:
            logging.error(f"Failed to delete employee {emp_id}: {e}")
            print(f"❌ Failed to delete employee {emp_id}: {e}")

    # ---------- CLOSE CONNECTION ----------
    def close_connection(self):
        """Close the database connection."""
        try:
            self.conn.close()
            print("✅ Database connection closed.")
            logging.info("Database connection closed.")
        except Exception as e:
            logging.error(f"Error closing connection: {e}")
            print(f"❌ Error closing connection: {e}")


if __name__ == "__main__":
    db = EmployeeDB()

    db.create_employee_table()
    db.insert_employee("John Doe", 30, "HR")
    db.insert_employee("Harsha", 28, "Engineering")
    db.fetch_employees()
    db.update_employee(emp_id=1, age=35)
    db.delete_employee(emp_id=2)
    db.fetch_employees()
    db.close_connection()
