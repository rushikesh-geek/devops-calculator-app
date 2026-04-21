# DevOps Calculator App 🚀

A production-ready Flask calculator application with automated CI/CD deployment to Render using GitHub Actions.

## 🎯 Features

- ✅ **REST API Calculator** - Add, subtract, multiply, divide operations
- ✅ **Automated Testing** - 14 comprehensive pytest tests
- ✅ **CI/CD Pipeline** - GitHub Actions workflow
- ✅ **Auto-Deployment** - Automatically deploys to Render on every push to `main`
- ✅ **Production Ready** - Gunicorn server, error handling, input validation

## 📊 Project Structure

```
devops-python-app/
├── app.py                      # Flask application with calculator logic
├── requirements.txt            # Python dependencies
├── test_app.py                 # Pytest tests
├── Procfile                    # Render deployment configuration
├── .gitignore                  # Git ignore rules
├── README.md                   # This file
├── SETUP_GUIDE.md              # Complete setup instructions
└── .github/
    └── workflows/
        └── ci-cd.yml           # GitHub Actions CI/CD pipeline
```

## 🚀 Quick Start

### 1. Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# Open browser
# http://localhost:5000
```

### 2. Run Tests

```bash
pytest test_app.py -v
```

Expected output: **14 tests PASSED** ✅

### 3. Deploy to Render

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for complete deployment instructions.

## 📡 API Endpoints

| Endpoint | Method | Parameters | Example |
|----------|--------|-----------|---------|
| `/` | GET | - | / |
| `/add` | GET | `a`, `b` | /add?a=5&b=3 → `{"result": 8}` |
| `/subtract` | GET | `a`, `b` | /subtract?a=10&b=3 → `{"result": 7}` |
| `/multiply` | GET | `a`, `b` | /multiply?a=6&b=7 → `{"result": 42}` |
| `/divide` | GET | `a`, `b` | /divide?a=20&b=4 → `{"result": 5.0}` |

### Error Handling

```bash
# Division by zero
GET /divide?a=5&b=0
Response: {"error": "Cannot divide by zero"}

# Invalid parameters
GET /add?a=invalid&b=3
Response: {"error": "Invalid input. Use ?a=number&b=number"}
```

## 🔄 CI/CD Pipeline

GitHub Actions automatically:

1. ✅ Checks out code
2. ✅ Sets up Python 3.11
3. ✅ Installs dependencies
4. ✅ Runs all tests
5. ✅ Verifies app starts
6. ✅ Deploys to Render (main branch only)

**Trigger:** Every push to `main` or `develop` branch

## 🧪 Tests Included

### Calculator Functions (5 tests)
- `test_add` - Basic addition
- `test_subtract` - Subtraction with negatives
- `test_multiply` - Multiplication including zero
- `test_divide` - Normal division
- `test_divide_by_zero` - Edge case error handling

### API Endpoints (7 tests)
- `test_home` - Home route with documentation
- `test_add_endpoint` - Add endpoint JSON response
- `test_subtract_endpoint` - Subtract endpoint
- `test_multiply_endpoint` - Multiply endpoint
- `test_divide_endpoint` - Divide endpoint
- `test_divide_by_zero_endpoint` - Error handling
- `test_invalid_parameters` - Input validation

### Edge Cases (2 tests)
- Divide by zero error
- Invalid parameter types

## 🛠️ Technologies

- **Framework:** Flask 2.3.3
- **Testing:** Pytest 7.4.2
- **Server:** Gunicorn 21.2.0
- **Language:** Python 3.11
- **CI/CD:** GitHub Actions
- **Deployment:** Render

## 📋 Requirements

- Python 3.11+
- Git
- GitHub account
- Render account (free)

## 🔐 Environment Setup

### GitHub Secrets Required

For auto-deployment to work, add these secrets to your GitHub repository:

- `RENDER_API_KEY` - Your Render API key
- `RENDER_SERVICE_ID` - Your Render service ID

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions.

## 📈 Deployment Status

Check deployment status:

1. **GitHub Actions:** https://github.com/YOUR_USERNAME/devops-calculator-app/actions
2. **Render Dashboard:** https://dashboard.render.com

## 🔗 Live Demo

Once deployed to Render, access your app at:
```
https://devops-calculator-app-[random-id].onrender.com
```

## 📚 Documentation

- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Complete step-by-step setup guide
- [GitHub Actions Docs](https://github.com/features/actions)
- [Render Docs](https://render.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com)

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make changes and test locally: `pytest test_app.py -v`
3. Commit: `git commit -m "Add feature"`
4. Push to your fork
5. Create a Pull Request

## 📄 License

MIT License - Feel free to use this project as a template!

## ✨ Features to Add

- [ ] More math operations (power, sqrt, modulo)
- [ ] Calculation history (database)
- [ ] User authentication
- [ ] Advanced error logging
- [ ] API documentation (Swagger/OpenAPI)
- [ ] Rate limiting
- [ ] Caching

---

**Happy Deploying! 🚀**
