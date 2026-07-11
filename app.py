from flask import Flask,request,jsonify
import json
import mysql.connector

app=Flask(__name__)

def get_con():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="kavya1729",
        database="Student_db"
    )

#post method
@app.route("/add", methods=["POST"])
def add_all():
    data = request.json
    conn = get_con()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students(id,name,age) VALUES(%s,%s,%s)", (data["id"], data["name"], data["age"]))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({
        "message": "successfully stored"
    })

#get method
@app.route("/getAll", methods=["GET"])
def get_All():
    conn = get_con()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(students)

#put method
@app.route("/put/<int:id>", methods=["PUT"])
def update(id):
    data = request.json
    conn = get_con()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name=%s, age=%s WHERE id=%s",
        (data["name"], data["age"], id))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({
        "message": "successfully updated"
    })

if __name__ == "__main__":
    app.run(debug=True)
