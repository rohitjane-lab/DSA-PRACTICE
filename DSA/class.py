# serverless_simulator.py
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import datetime

class LambdaSimulator(BaseHTTPRequestHandler):
    def do_POST(self):
        try:

            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length)
            event = json.loads(body.decode()) if body else {}

            # Your Lambda function
            result = self.lambda_handler(event)

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())

        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode())

    def lambda_handler(self, event):
        name = event.get('name', 'World')
        return {
            'statusCode': 200,
            'body': f'Hello, {name}!',
            'timestamp': str(datetime.datetime.now()),
            'message': 'Serverless function executed successfully'
        }
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
# Fixed: Removed emoji from bytes string
        self.wfile.write(b"""
        <html><body style="font-family: Arial; padding:20px;">
        <h2>Serverless Function Running</h2>
        <p>Send POST request to test</p>
        <pre>curl -X POST http://localhost:8080 -H "Content-Type: application/json" -d'{"name":"Student"}'</pre>
        </body></html>
        """)
if __name__ == '__main__':
            print("="*50)
            print("SERVERLESS SIMULATOR RUNNING")
            print("URL: http://localhost:8080")
            print("="*50)
            HTTPServer(('localhost', 8080), LambdaSimulator).serve_forever()