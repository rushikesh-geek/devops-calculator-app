import pytest
from app import app, add, subtract, multiply, divide


@pytest.fixture
def client():
    """Flask test client fixture."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestCalculatorFunctions:
    """Test calculator functions."""

    def test_add(self):
        """Test addition."""
        assert add(5, 3) == 8
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

    def test_subtract(self):
        """Test subtraction."""
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(-1, -1) == 0

    def test_multiply(self):
        """Test multiplication."""
        assert multiply(5, 3) == 15
        assert multiply(-1, 5) == -5
        assert multiply(0, 100) == 0

    def test_divide(self):
        """Test division."""
        assert divide(15, 3) == 5
        assert divide(10, 2) == 5.0
        assert divide(-10, 2) == -5.0

    def test_divide_by_zero(self):
        """Test divide by zero edge case."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)


class TestAPIEndpoints:
    """Test Flask API endpoints."""

    def test_home(self, client):
        """Test home endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.get_json()
        assert "message" in data
        assert "endpoints" in data

    def test_add_endpoint(self, client):
        """Test add API endpoint."""
        response = client.get("/add?a=5&b=3")
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 8
        assert data["operation"] == "add"

    def test_subtract_endpoint(self, client):
        """Test subtract API endpoint."""
        response = client.get("/subtract?a=10&b=4")
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 6
        assert data["operation"] == "subtract"

    def test_multiply_endpoint(self, client):
        """Test multiply API endpoint."""
        response = client.get("/multiply?a=6&b=7")
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 42
        assert data["operation"] == "multiply"

    def test_divide_endpoint(self, client):
        """Test divide API endpoint."""
        response = client.get("/divide?a=20&b=4")
        assert response.status_code == 200
        data = response.get_json()
        assert data["result"] == 5.0
        assert data["operation"] == "divide"

    def test_divide_by_zero_endpoint(self, client):
        """Test divide by zero error handling."""
        response = client.get("/divide?a=5&b=0")
        assert response.status_code == 400
        data = response.get_json()
        assert "error" in data
        assert "divide by zero" in data["error"].lower()

    def test_invalid_parameters(self, client):
        """Test invalid parameter handling."""
        response = client.get("/add?a=invalid&b=3")
        assert response.status_code == 400
        data = response.get_json()
        assert "error" in data
