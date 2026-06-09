from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Hotel Booking Backend Running"

@app.route('/hotels')
def hotels():

    hotel_list = [
        {
            "id":1,
            "name":"Beach Resort",
            "price":2500
        },
        {
            "id":2,
            "name":"Ocean View",
            "price":3500
        }
    ]

    return jsonify(hotel_list)

if __name__ == '__main__':
    app.run(debug=True)