# serverless_simulator.py
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class LambdaSimulator(BaseHTTPRequestHandler):
	def do_POST(self):
		try:
			length = int(self.headers.get("Content-Length", 0))
			body = self.rfile.read(length)
			event = json.loads(body.decode("utf-8")) if body else {}

			result = self.lambda_handler(event)
			response = json.dumps(result).encode("utf-8")
			self.send_response(200)
			self.send_header("Content-Type", "application/json; charset=utf-8")
			self.send_header("Content-Length", str(len(response)))
			self.end_headers()
			self.wfile.write(response)
		except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as error:
			response = json.dumps({"error": str(error)}).encode("utf-8")
			self.send_response(400)
			self.send_header("Content-Type", "application/json; charset=utf-8")
			self.send_header("Content-Length", str(len(response)))
			self.end_headers()
			self.wfile.write(response)

	def lambda_handler(self, event):
		if not isinstance(event, dict):
			raise ValueError("The request body must be a JSON object.")

		name = event.get("name", "World")
		return {
			"statusCode": 200,
			"body": f"Hello, {name}!",
			"timestamp": datetime.now().isoformat(timespec="seconds"),
			"message": "Serverless function executed successfully",
		}

	def do_GET(self):
		page = b"""<!doctype html>
<html><body style="font-family: Arial, sans-serif; padding: 20px;">
<h2>Serverless Function Running</h2>
<p>Send a POST request with a JSON body to test it.</p>
<pre>curl -X POST http://localhost:8080 -H "Content-Type: application/json" -d '{"name":"Student"}'</pre>
</body></html>
"""
		self.send_response(200)
		self.send_header("Content-Type", "text/html; charset=utf-8")
		self.send_header("Content-Length", str(len(page)))
		self.end_headers()
		self.wfile.write(page)


if __name__ == "__main__":
	print("=" * 50)
	print("SERVERLESS SIMULATOR RUNNING")
	print("URL: http://localhost:8080")
	print("=" * 50)
	HTTPServer(("localhost", 8080), LambdaSimulator).serve_forever()