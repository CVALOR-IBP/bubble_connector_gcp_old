# GCP Bubble Connector

## Repository Status

**Current Branch:** `main`  
**Other Branches:** `chore/hold-untracked-changes-20251007`  
**Latest Updated:** 2025-01-27 17:57:23 CST

### Branch Differences
- **main**: Production-ready codebase with Flask application for Bubble.io integration
- **chore/hold-untracked-changes-20251007**: Contains uncommitted changes including new files and modifications

## Purpose

This repository contains a Python Flask application that serves as a connector between Bubble.io applications and Google Cloud Platform (GCP) PostgreSQL databases. The application synchronizes data between Bubble.io records and a PostgreSQL database hosted on Google Cloud SQL.

### Key Decisions Made
- **Database Schema Strategy**: Uses separate schemas for live (`bubble_live`) and test environments (`bubble_cvtest_{version}`)
- **Data Synchronization**: Implements timestamp-based conflict resolution to ensure database records are never overwritten with older data
- **Security**: Uses Google Cloud SQL Connector for secure database connections without exposing credentials
- **Error Handling**: Comprehensive validation of request data and graceful error responses
- **Environment Separation**: Supports both live and test versions of Bubble applications

## Technologies

- **Python 3.x** - Core application language
- **Flask** - Web framework for HTTP endpoints
- **Google Cloud SQL Connector** - Secure database connectivity
- **PostgreSQL** - Database backend (hosted on GCP)
- **SQLAlchemy** - Database ORM and connection pooling
- **pg8000** - PostgreSQL database adapter
- **Bubble.io API** - External data source integration

## External Connections

- **Google Cloud Platform**: Hosts PostgreSQL database and application deployment
- **Bubble.io**: Source application for data synchronization
- **Google Cloud Run**: Intended deployment target (containerized)

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Google Cloud SDK (`gcloud`)
- Access to GCP project with Cloud SQL instance
- Bubble.io API credentials

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd gcp_bubble_connector
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Copy `variables.env` and update with your credentials:
     - `INSTANCE_CONNECTION_NAME`: GCP Cloud SQL instance connection string
     - `DB_USER`: Database username
     - `DB_PASS`: Database password
     - `DB_NAME`: Database name
     - `BUBBLE_API_KEY`: Bubble.io API key
     - `BUBBLE_BASE_URL`: Bubble.io application URL

5. **Authenticate with Google Cloud**
   ```bash
   gcloud auth login
   gcloud config set project <your-project-id>
   ```

6. **Run locally**
   ```bash
   python main.py
   ```

### Production Deployment
- Deploy to Google Cloud Run using the provided deployment script in `_examples/`
- Ensure all environment variables are configured in Cloud Run
- Database connection uses private IP for security

## Directory Structure

```
gcp_bubble_connector/
├── main.py                    # Main Flask application and API endpoints
├── requirements.txt           # Python dependencies
├── variables.env             # Environment variables template
├── README.md                 # This documentation
├── _examples/                # Usage examples and deployment scripts
│   ├── gcp_deploy_to_cloudrun.txt    # Cloud Run deployment commands
│   ├── request_delete_record.txt      # DELETE record API example
│   ├── request_insert_record.txt     # INSERT record API example
│   └── request_update_record.txt     # UPDATE record API example
└── __pycache__/              # Python bytecode cache (ignored)
```

### File Purposes

- **main.py**: Contains the Flask application with the `/recordupdate` endpoint that handles Bubble.io data synchronization
- **requirements.txt**: Lists all Python package dependencies with specific versions
- **variables.env**: Template for environment variables needed for database and API connections
- **_examples/**: Contains practical examples for API usage and deployment
  - **gcp_deploy_to_cloudrun.txt**: Commands to deploy the application to Google Cloud Run
  - **request_*.txt**: cURL examples for testing different record operations (INSERT, UPDATE, DELETE)

## API Endpoints

### POST /recordupdate
Synchronizes records between Bubble.io and PostgreSQL database.

**Request Body:**
```json
{
  "app_type": "user",
  "app_version": "live",
  "record_action": "INSERT|UPDATE|DELETE",
  "record_id": "123"
}
```

**Response:**
```json
{
  "message": "record inserted",
  "needs_full_sync": false,
  "status_code": 200
}
```

## Development Notes

- The application uses SQLAlchemy connection pooling for efficient database access
- All database identifiers are converted to lowercase with underscores for PostgreSQL compatibility
- Reserved SQL words are handled to prevent database errors
- Timestamp-based conflict resolution ensures data integrity
- Comprehensive error handling and logging for debugging
 
