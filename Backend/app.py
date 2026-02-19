from flask import Flask, jsonify, request
from flask_mysqldb import MySQL
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Harish@2006'
app.config['MYSQL_DB'] = 'example'

sql = MySQL(app)


@app.route('/', methods=['GET'])
def index():
    return jsonify({'data': 'hello world'})

@app.route('/register', methods=['POST'])
def Register():
    try:
        user_name = request.json.get('Name')
        password = request.json.get('Password')
        cursor = sql.connection.cursor()
        cursor.execute("SELECT * FROM login WHERE name = %s", (user_name,))
        existing_user = cursor.fetchone() # fetch the rows
        if existing_user:
            return jsonify({"message": "User already exists"})
        if len(password)==8:
            cursor.execute(
                "INSERT INTO login (name, password) VALUES (%s, %s)",
                (user_name, password)
            )
        else:
            return jsonify({"message":"Password must match the length"})
        sql.connection.commit()
        cursor.close()
        return jsonify({"message": "User registered successfully"})

    except Exception as e:
        return jsonify({"error": str(e)})


@app.route('/login', methods=['POST'])
def login():
    if request.method == 'POST':
        name = request.json.get('Name')
        password = request.json.get('Password')

        cursor = sql.connection.cursor()
        cursor.execute(
            "SELECT * FROM Login WHERE Name = %s AND Password = %s",
            (name, password)
        )
        user = cursor.fetchone()
        if user:
            return {"message": "Login successful"}, 200
        else:
            return {"message": "Invalid credentials"}, 401



@app.route('/data', methods=['GET', 'POST'])
def data():
    if request.method == "POST":
        name = request.json.get('Name')
        age = request.json.get('Age')

        cursor = sql.connection.cursor()   

        cursor.execute(
            "INSERT INTO details (name, age) VALUES (%s, %s)",
            (name, age)
        )

        sql.connection.commit()   
        cursor.close()

        return jsonify({"message": "User added successfully"})

    return jsonify({"message": "Send POST request"})


if __name__ == "__main__":
    app.run(debug=True)
