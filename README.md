# WellSleep Backend API

A minimal Flask REST API with PostgreSQL database for demonstration purposes.

## Features

- ✅ Flask REST API
- ✅ PostgreSQL database integration
- ✅ GET and POST endpoints
- ✅ CORS enabled
- ✅ Environment configuration
- ✅ Auto database initialization

## Prerequisites

- Python 3.8+
- PostgreSQL 12+

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd wellsleep-be
```

### 2. Create virtual environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up PostgreSQL database

Create a PostgreSQL database:

```sql
CREATE DATABASE wellsleep_db;
```

### 5. Configure environment variables

Create a `.env` file in the root directory:

```env
# Database Configuration
DB_HOST=localhost
DB_NAME=wellsleep_db
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_PORT=5432

# Flask Configuration
PORT=5000
DEBUG=True
```

## Running the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### 1. Home / Hello World
```
GET /
```

**Response:**
```json
{
  "message": "Hello World! Welcome to WellSleep API",
  "status": "success"
}
```

### 2. Health Check
```
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "database": "connected"
}
```

### 3. Get All Messages
```
GET /api/messages
```

**Response:**
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "content": "Hello World",
      "created_at": "2025-11-06T10:30:00"
    }
  ],
  "count": 1
}
```

### 4. Create a Message
```
POST /api/messages
Content-Type: application/json
```

**Request Body:**
```json
{
  "content": "Your message here"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Message created successfully",
  "data": {
    "id": 1,
    "content": "Your message here",
    "created_at": "2025-11-06T10:30:00"
  }
}
```

## Testing the API

### Using cURL

**GET Request:**
```bash
curl http://localhost:5000/api/messages
```

**POST Request:**
```bash
curl -X POST http://localhost:5000/api/messages \
  -H "Content-Type: application/json" \
  -d "{\"content\": \"Hello World\"}"
```

### Using Python

```python
import requests

# GET request
response = requests.get('http://localhost:5000/api/messages')
print(response.json())

# POST request
data = {'content': 'Hello World'}
response = requests.post('http://localhost:5000/api/messages', json=data)
print(response.json())
```

## Database Schema

The application automatically creates a `messages` table on startup:

```sql
CREATE TABLE messages (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Project Structure

```
wellsleep-be/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Troubleshooting

### Database Connection Error

If you see "Database connection failed":
1. Ensure PostgreSQL is running
2. Verify database credentials in `.env`
3. Confirm the database `wellsleep_db` exists

### Port Already in Use

If port 5000 is busy, change `PORT` in `.env` or run:
```bash
# Windows
$env:PORT=5001; python app.py

# macOS/Linux
PORT=5001 python app.py
```

## License

MIT



