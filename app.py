import logging
from flask import Flask, request, jsonify, render_template
from caesar import caesar_cipher, validate_input

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change in production

@app.route('/')
def home():
    """Serve the main web interface."""
    logger.info("Home page accessed")
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    """
    Process encryption/decryption requests.
    
    Expected JSON format:
    {
        "message": "text to process",
        "shift": integer_shift_value,
        "mode": "encrypt" or "decrypt"
    }
    
    Returns:
        JSON response with result or error message
    """
    try:
        # Validate request data
        if not request.is_json:
            logger.warning("Invalid content type - not JSON")
            return jsonify({'error': 'Content-Type must be application/json'}), 400
        
        data = request.json
        
        # Check required fields
        required_fields = ['message', 'shift', 'mode']
        for field in required_fields:
            if field not in data:
                logger.warning(f"Missing required field: {field}")
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        message = data['message']
        shift = data['shift']
        mode = data['mode']
        
        # Validate input parameters
        is_valid, error_msg = validate_input(message, shift, mode)
        if not is_valid:
            logger.warning(f"Input validation failed: {error_msg}")
            return jsonify({'error': error_msg}), 400
        
        # Process the cipher
        result = caesar_cipher(message, shift, mode)
        logger.info(f"Successfully processed {mode} request")
        
        return jsonify({'result': result})
        
    except ValueError as e:
        logger.error(f"Value error: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'error': 'An unexpected error occurred'}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    logger.warning(f"404 error: {request.url}")
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"500 error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    logger.info("Starting Caesar Cipher application")
    app.run(debug=True, host='127.0.0.1', port=5000)
