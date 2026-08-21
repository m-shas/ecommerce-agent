# E-Commerce Purchasing Agent

A Python-based AI agent simulation that queries products from retailers, ranks offers based on user weights (price vs rating), optimizes total costs using valid coupon codes, and executes simulated checkout and order tracking flows.

## 📁 Architecture & Structure

```
ecommerce-agent/
├── app.py              # CLI entry point to run the agent
├── requirements.txt    # Project dependencies (standard library only)
├── src/
│   └── agent/
│       ├── __init__.py
│       ├── core.py      # Core Agent orchestrator class
│       └── services/    # Modular business logic engines
│           ├── __init__.py
│           ├── search.py        # Search and product normalization
│           ├── price.py         # Effective price calculation and ranking
│           ├── coupon.py        # Coupon fetching, validation, and optimization
│           ├── checkout.py      # Authorization and purchase flow
│           ├── notification.py  # User alert delivery (simulated)
│           └── tracking.py      # Post-purchase tracking setup
└── tests/
    └── test_agent.py   # Unit tests verifying core pipeline logic
```

## 🚀 Getting Started

### Installation
No external libraries are required. Simply clone and ensure Python 3.8+ is installed.

### Execution
Run the CLI script by specifying a product search query:
```bash
python app.py "Smartphone"
```

## 🧪 Testing

The project uses Python's built-in `unittest` framework. Run all tests with:
```bash
python -m unittest discover -s tests
```
