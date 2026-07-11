from flask import Flask,jsonify,request
import json
import mysql.connector

#start the flask application
app=Flask(__name__)

def get_con():
    return mysql.connector.connection(
        host="localhost",
        username="root",
        password="kavya1729",
        database="Student_db"
        
    )
    
#post method
@app.route("/mani",methods=["POST"])
def add():
    data=request.json
    conn=get_con()
    cursor=conn.cursor()
    cursor.execute("INSERT INTO students(id,name,age) VALUES(%s,%s,%s) ",(data["id"],data["name"],data["age"]))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({
        "message":"sucessfully stored"
    })
if __name__=="__main__":
    app.run(debug=True)