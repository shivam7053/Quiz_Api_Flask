from flask import jsonify

def register_errorhandlers(app):
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "not found"}), 404

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": "bad request"}), 400

# call this from create_app if you want to register globally
# (optional) but we already import module in create_app to ensure it's available.
