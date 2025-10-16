# Payment Tracking System

A simple FastAPI application for tracking company payments with a web dashboard.

## Features

- **Payment Management**: Create, read, update, and delete payment records
- **Dashboard**: Web-based interface for viewing payments and metrics
- **Filtering**: Filter payments by user, status, region, and currency
- **Metrics**: Track payment statistics and summaries
- **Type Safety**: Complete type hints and annotations throughout

## Project Structure

```
cto_demo_1/
├── api.py          # FastAPI application and routes
├── db.py           # SQLite database management
├── metrics.py      # Payment data models and metrics
├── ui.py           # HTML dashboard
├── requirements.txt # Python dependencies
└── README.md       # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python api.py
```

Or using uvicorn directly:

```bash
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Access the Application

- **Dashboard**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## API Endpoints

### Payment Management

- `POST /pay` - Create a new payment
- `GET /pay` - List payments (with filtering options)
- `GET /pay/{payment_id}` - Get a specific payment
- `PUT /pay/{payment_id}` - Update a payment
- `DELETE /pay/{payment_id}` - Delete a payment

### Metrics

- `GET /pay/metrics/summary` - Get payment metrics summary
- `GET /pay/metrics/by-region` - Get payments grouped by region
- `GET /pay/metrics/by-currency` - Get payments grouped by currency

## Payment Data Model

Each payment record includes:

- `id`: Unique identifier (auto-generated)
- `user_id`: User identifier (string)
- `amount`: Payment amount (float)
- `region`: Geographic region (string)
- `currency`: Currency code (USD, EUR, GBP, CAD, AUD)
- `status`: Payment status (pending, completed, failed, cancelled, refunded)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Example Usage

### Create a Payment

```bash
curl -X POST "http://localhost:8000/pay" \
     -H "Content-Type: application/json" \
     -d '{
       "user_id": "user123",
       "amount": 99.99,
       "region": "North America",
       "currency": "USD",
       "status": "pending"
     }'
```

### Get Payments

```bash
curl "http://localhost:8000/pay?limit=10&status=completed"
```

### Get Payment Metrics

```bash
curl "http://localhost:8000/pay/metrics/summary"
```

## Database

The application uses SQLite for data storage. The database file (`payments.db`) will be created automatically when you first run the application.

## Development

The application includes:

- **Type Hints**: Complete type annotations for all functions and classes
- **Error Handling**: Comprehensive error handling with HTTP status codes
- **Validation**: Input validation using Pydantic models
- **Documentation**: Auto-generated API documentation via FastAPI

## Technologies Used

- **FastAPI**: Modern web framework for building APIs
- **SQLite**: Lightweight database for data storage
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server for running the application
- **HTML/CSS/JavaScript**: Frontend dashboard

## License

This project is for demonstration purposes.
