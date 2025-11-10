
from flask import Flask, jsonify, request

def create_app(config=None):
    app = Flask(__name__)
    if config:
        app.config.update(config)

    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({'status':'ok'}), 200

    @app.route('/api/members', methods=['GET'])
    def list_members():
        # sample static data — replace with DB in real project
        members = [
            {'id':1, 'name':'Alice', 'membership':'premium'},
            {'id':2, 'name':'Bob', 'membership':'basic'}
        ]
        return jsonify(members), 200

    @app.route('/api/members', methods=['POST'])
    def add_member():
        data = request.get_json() or {}
        member = {'id': 3, 'name': data.get('name','unknown'), 'membership': data.get('membership','basic')}
        return jsonify(member), 201

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000)
