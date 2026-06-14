from flask import Flask, render_template, request
import pyodbc

app = Flask(__name__)
pilihan = "q1"

# Sesuaikan dengan SQL Server milikmu
SERVER = "LAPTOP-UEK5QKR6"
DATABASE = "ContohBasisDataCompany"

def get_connection():
    return pyodbc.connect(
        f"DRIVER={{SQL Server}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        f"Trusted_Connection=yes;"
    )

@app.route("/", methods=["GET", "POST"])
def home():

    results = []
    columns = []
    pilihan = "q1"
    
    if request.method == "POST":

        pilihan = request.form["query_choice"]

        queries = {

            "q1": """
            select distinct
            concat(e.first_name, ' ', e.last_name) as employee_name,  
            'Memiliki tanggungan' as status_tanggungan
            from employees e
            join dependents d on d.employee_id = e.employee_id
            """,

            "q2": """
            SELECT r.region_name, c.country_name, COUNT(d.department_id) AS jumlah_departemen
            FROM regions r
            LEFT JOIN countries c ON r.region_id = c.region_id
            LEFT JOIN locations l ON c.country_id = l.country_id
            LEFT JOIN departments d ON l.location_id = d.location_id
            GROUP BY r.region_name, c.country_name
            ORDER BY r.region_name, c.country_name
            """,

            "q3": """
            select concat (first_name, ' ', last_name) as employee_name, e.salary, (j.max_salary - e.salary) as salary_gap
            from employees e
            join jobs j on j.job_id = e.job_id
            """
        }

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(queries[pilihan])

        columns = [column[0] for column in cursor.description]

        results = cursor.fetchall()

        conn.close()

    return render_template(
        "employee.html",
        results=results,
        columns=columns,
        pilihan=pilihan
    )

if __name__ == "__main__":
    app.run(debug=True)