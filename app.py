from flask import Flask, request, jsonify
from database import query_db

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Weather API is running 🌦️"})

@app.route('/weather', methods=['GET'])
def get_weather():
    month = request.args.get('month')
    day = request.args.get('day')

    query = "SELECT * FROM weather_data WHERE 1=1"
    if month:
        query += f" AND month = {int(month)}"
    if day:
        query += f" AND day = {int(day)}"

    df = query_db(query)
    return df.to_json(orient="records")

@app.route('/temperature_stats', methods=['GET'])
def get_temp_stats():
    year = request.args.get('year')
    if not year:
        return jsonify({"error": "Please provide a year (e.g. ?year=2015)"}), 400

    query = f"""
    SELECT month,
           MAX(temperature) AS max_temp,
           AVG(temperature) AS avg_temp,
           MIN(temperature) AS min_temp
    FROM weather_data
    WHERE year = {int(year)}
    GROUP BY month
    ORDER BY month
    """
    df = query_db(query)
    return df.to_json(orient="records")

if __name__ == "__main__":
    app.run(debug=True)
