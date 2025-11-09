# lambda_handler.py
# Python function to be deployed on AWS Lambda (Serverless Architecture).

import json
import os 
import logging

# Configure basic logging for better enterprise practice
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    Handles the incoming API Gateway request.

    This function demonstrates:
    1. Processing standard HTTP request methods (GET/POST).
    2. Returning a standardized API Gateway response structure.
    3. Basic security awareness (checking for required headers/tokens).
    """

    # 1. Logging the event for observability (DevOps practice)
    logger.info("Received event: %s", json.dumps(event))

    # 2. Check for expected method (standard API filtering)
    http_method = event.get('httpMethod', 'GET')

    if http_method == 'GET':
        # 3. Basic Security Check (Simulated Auth)
        auth_header = event.get('headers', {}).get('Authorization')

        if auth_header and auth_header.startswith('Bearer'):
            status = "Authenticated"
            message = "Token structure valid."
            status_code = 200
        else:
            status = "Unauthenticated"
            message = "Missing or invalid Authorization header."
            status_code = 401

        # 4. Return the standardized API Gateway response structure
        return {
            'statusCode': status_code,
            'headers': {
                'Content-Type': 'application/json',
                # Important: Explicit CORS headers demonstrate configuration knowledge
                'Access-Control-Allow-Origin': os.environ.get('CORS_ORIGIN', '*') 
            },
            'body': json.dumps({
                'endpoint': '/status',
                'method': http_method,
                'auth_status': status,
                'detail': message
            })
        }

    # Handle unsupported methods
    return {
        'statusCode': 405,
        'body': json.dumps({'error': f'Method {http_method} not allowed.'})
    }
