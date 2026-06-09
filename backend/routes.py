from flask import jsonify

hotels = [
    {"id":1,"name":"Beach Resort","price":2500},
    {"id":2,"name":"Ocean View","price":3500}
]

def register_routes(app):

    @app.route('/hotels')
    def get_hotels():
        return jsonify(hotels)