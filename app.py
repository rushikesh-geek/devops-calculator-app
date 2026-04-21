from flask import Flask, request, jsonify

app = Flask(__name__)


# Calculator functions
def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b. Raises ValueError if b is 0."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Routes
@app.route("/")
def home():
    """Welcome message and API documentation."""
    return jsonify({
        "message": "Welcome to the DevOps Calculator API",
        "endpoints": {
            "add": "/add?a=5&b=3",
            "subtract": "/subtract?a=5&b=3",
            "multiply": "/multiply?a=5&b=3",
            "divide": "/divide?a=5&b=3"
        }
    })


@app.route("/add")
def add_endpoint():
    """Add endpoint: /add?a=5&b=3"""
    try:
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
        result = add(a, b)
        return jsonify({"operation": "add", "a": a, "b": b, "result": result})
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid input. Use ?a=number&b=number"}), 400


@app.route("/subtract")
def subtract_endpoint():
    """Subtract endpoint: /subtract?a=5&b=3"""
    try:
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
        result = subtract(a, b)
        return jsonify({"operation": "subtract", "a": a, "b": b, "result": result})
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid input. Use ?a=number&b=number"}), 400


@app.route("/multiply")
def multiply_endpoint():
    """Multiply endpoint: /multiply?a=5&b=3"""
    try:
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
        result = multiply(a, b)
        return jsonify({"operation": "multiply", "a": a, "b": b, "result": result})
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid input. Use ?a=number&b=number"}), 400


@app.route("/divide")
def divide_endpoint():
    """Divide endpoint: /divide?a=5&b=3"""
    try:
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
        result = divide(a, b)
        return jsonify({"operation": "divide", "a": a, "b": b, "result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except (TypeError, ZeroDivisionError):
        return jsonify({"error": "Invalid input. Use ?a=number&b=number"}), 400


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
