# Generic CRM with Five9 Integration

A Flask-based generic CRM application with embedded Five9 softphone integration. This application automatically screen pops CRM records when calls are accepted based on the incoming phone number.

## Features

- **Generic CRM**: Manage contacts with name, phone, email, company, and notes
- **Five9 Integration**: Embedded Five9 Agent Desktop Toolkit (ADT) softphone
- **Automatic Screen Pop**: When a call is accepted, the system automatically searches for and displays the CRM record matching the incoming phone number
- **RESTful API**: Full CRUD operations for contacts
- **Modern UI**: Clean, responsive interface

## Prerequisites

- Python 3.7 or higher
- Five9 account with Agent Desktop Toolkit Plus (ADT) access
- Five9 ADT URL (provided by your Five9 administrator)

## Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

### Five9 ADT URL

You need to configure the Five9 ADT URL to embed the softphone. You can do this in two ways:

1. **URL Parameter** (Recommended for testing):
   - Access the application with: `http://localhost:5000/?adtUrl=YOUR_FIVE9_ADT_URL`
   - Replace `YOUR_FIVE9_ADT_URL` with your actual Five9 ADT embed URL

2. **Modify the code** (For production):
   - Edit `templates/index.html`
   - In the `getAdtUrl()` function, replace the return value with your Five9 ADT URL
   - The URL format is typically: `https://app.five9.com/appsvcs/rs/sdk/embed?...`

### Getting Your Five9 ADT URL

1. Log into your Five9 account
2. Navigate to Agent Desktop Toolkit configuration
3. Generate an embed URL with the appropriate parameters
4. The URL should include authentication and configuration parameters

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. If using URL parameter for ADT URL:
```
http://localhost:5000/?adtUrl=YOUR_FIVE9_ADT_URL
```

## Usage

### Managing Contacts

- **View Contacts**: All contacts are displayed in the left sidebar
- **Add Contact**: Click "Add Contact" button (you can add this button to the UI)
- **View Details**: Click on any contact in the sidebar to view details
- **Screen Pop**: When a call is accepted, the matching contact is automatically displayed

### Screen Pop Functionality

When a call is accepted through the Five9 softphone:

1. The system extracts the incoming phone number from the call data
2. It searches the CRM database for a matching contact
3. If found, the contact details are automatically displayed
4. The contact is highlighted in the sidebar

### Phone Number Matching

The system uses intelligent phone number matching:
- Normalizes phone numbers (removes spaces, dashes, etc.)
- Matches exact numbers
- Matches last 10 digits for numbers with different formatting
- Handles international formats with `+` prefix

## API Endpoints

### Contacts

- `GET /api/contacts` - Get all contacts
- `POST /api/contacts` - Create a new contact
- `GET /api/contacts/<id>` - Get a specific contact
- `PUT /api/contacts/<id>` - Update a contact
- `DELETE /api/contacts/<id>` - Delete a contact
- `GET /api/contacts/search?phone=<number>` - Search contacts by phone
- `GET /api/contacts/by-phone/<number>` - Get contact by phone number (for screen pop)

## Five9 SDK Integration

The application uses the Five9 CRM SDK JavaScript library to:

- Register screen pop callbacks
- Handle call events (accepted, started, ended)
- Communicate with the embedded ADT iframe
- Trigger screen pops based on call data

### SDK Callbacks Implemented

- `screenPop`: Triggered when Five9 requests a screen pop
- `callAccepted`: Triggered when a call is accepted
- `callStarted`: Triggered when a call starts
- `callEnded`: Triggered when a call ends
- `search`: Provides search functionality to Five9

## Data Storage

Currently, the application uses in-memory storage. All data is lost when the server restarts.

For production use, consider:
- SQLite database
- PostgreSQL
- MySQL
- Other database solutions

## Development

### Project Structure

```
.
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── templates/
    └── index.html        # Main HTML template with Five9 integration
```

### Adding Database Support

To add persistent storage, modify `app.py` to use a database:

```python
from flask_sqlalchemy import SQLAlchemy

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
db = SQLAlchemy(app)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    # ... other fields
```

## Troubleshooting

### Five9 Softphone Not Loading

- Verify your ADT URL is correct
- Check browser console for errors
- Ensure you have proper Five9 permissions
- Verify the ADT URL includes all required parameters

### Screen Pop Not Working

- Check browser console for JavaScript errors
- Verify phone numbers in CRM match incoming call numbers
- Ensure Five9 SDK is loaded correctly
- Check that call events are being received

### CORS Issues

If you encounter CORS issues, you may need to configure Flask CORS:

```python
from flask_cors import CORS
CORS(app)
```

## License

This is a sample application for demonstration purposes.

## Support

For Five9 SDK documentation, visit:
https://app.five9.com/dev/sdk/crm/latest/doc/index.html


