from flask import Flask
from flask import jsonify
import datetime
import socket

app = Flask(__name__)

@app.route('/api/v1/details')
def details():
    return jsonify({
        'name': 'John Doe',
        'age': 30,
        'email': 'john.doe@example.com'.capitalize(),
        'time': datetime.datetime.now().isoformat(),
        'hostname': socket.gethostname()
    })

@app.route('/api/v1/healthz')
def healthz():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)