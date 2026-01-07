from flask import Flask, jsonify, request
import socket
from datetime import datetime

app = Flask(__name__)

# Configure logging
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.before_request
def log_request():
    """Log incoming requests"""
    logger.info(f"Request: {request.method} {request.path} from {request.remote_addr}")


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/info', methods=['GET'])
def info():
    """Return backend information"""
    return jsonify({
        'hostname': socket.gethostname(),
        'timestamp': datetime.now().isoformat(),
        'client_ip': request.headers.get('X-Real-IP', request.remote_addr),
        'forwarded_for': request.headers.get('X-Forwarded-For', 'N/A')
    }), 200


@app.route('/api/data', methods=['GET'])
def data():
    """Sample data endpoint for testing rate limiting"""
    return jsonify({
        'message': 'Sample data response',
        'data': [
            {'id': 1, 'name': 'Item 1'},
            {'id': 2, 'name': 'Item 2'},
            {'id': 3, 'name': 'Item 3'}
        ],
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api', methods=['GET'])
def api_root():
    """API root endpoint"""
    return jsonify({
        'message': 'API is running',
        'endpoints': ['/api/health', '/api/info', '/api/data']
    }), 200


if __name__ == '__main__':
    # This is for development only, gunicorn will be used in production
    app.run(host='0.0.0.0', port=5000, debug=False)
