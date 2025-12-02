from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
# Enable CORS to allow requests from different origins (e.g., IDE preview servers)
CORS(app)

# In-memory storage for CRM records (in production, use a database)
crm_records = [
    {
        'id': 1,
        'name': 'John Doe',
        'phone': '+1234567890',
        'email': 'john.doe@example.com',
        'company': 'Acme Corp',
        'notes': 'Regular customer',
        'created_at': datetime.now().isoformat()
    },
    {
        'id': 2,
        'name': 'Jane Smith',
        'phone': '+1987654321',
        'email': 'jane.smith@example.com',
        'company': 'Tech Solutions',
        'notes': 'Interested in premium plan',
        'created_at': datetime.now().isoformat()
    },
    {
        'id': 3,
        'name': 'Bob Johnson',
        'phone': '+1555555555',
        'email': 'bob.johnson@example.com',
        'company': 'Global Industries',
        'notes': 'VIP client',
        'created_at': datetime.now().isoformat()
    }
]

next_id = 4

def normalize_phone(phone):
    """Normalize phone number for comparison (remove spaces, dashes, parentheses, etc.)"""
    if not phone:
        return ''
    # Remove all non-digit characters except +
    normalized = ''.join(c for c in phone if c.isdigit() or c == '+')
    # If no +, try to match last 10 digits
    if '+' not in normalized and len(normalized) > 10:
        normalized = normalized[-10:]
    return normalized

@app.route('/')
def index():
    """Main page with embedded Five9 softphone"""
    return render_template('index.html')

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    """Get all CRM contacts"""
    return jsonify(crm_records)

@app.route('/api/contacts', methods=['POST'])
def create_contact():
    """Create a new CRM contact"""
    global next_id
    
    # Check if request has JSON data
    if not request.json:
        return jsonify({'error': 'Request must contain JSON data'}), 400
    
    data = request.json
    
    # Validate required fields
    if not data.get('name') or not data.get('name').strip():
        return jsonify({'error': 'Name is required'}), 400
    
    if not data.get('phone') or not data.get('phone').strip():
        return jsonify({'error': 'Phone is required'}), 400
    
    try:
        new_contact = {
            'id': next_id,
            'name': data.get('name', '').strip(),
            'phone': data.get('phone', '').strip(),
            'email': data.get('email', '').strip() if data.get('email') else '',
            'company': data.get('company', '').strip() if data.get('company') else '',
            'notes': data.get('notes', '').strip() if data.get('notes') else '',
            'created_at': datetime.now().isoformat()
        }
        
        crm_records.append(new_contact)
        next_id += 1
        
        return jsonify(new_contact), 201
    except Exception as e:
        return jsonify({'error': f'Error creating contact: {str(e)}'}), 500

@app.route('/api/contacts/<int:contact_id>', methods=['GET'])
def get_contact(contact_id):
    """Get a specific contact by ID"""
    contact = next((c for c in crm_records if c['id'] == contact_id), None)
    if contact:
        return jsonify(contact)
    return jsonify({'error': 'Contact not found'}), 404

@app.route('/api/contacts/<int:contact_id>', methods=['PUT'])
def update_contact(contact_id):
    """Update a contact"""
    contact = next((c for c in crm_records if c['id'] == contact_id), None)
    if not contact:
        return jsonify({'error': 'Contact not found'}), 404
    
    data = request.json
    contact.update({
        'name': data.get('name', contact['name']),
        'phone': data.get('phone', contact['phone']),
        'email': data.get('email', contact['email']),
        'company': data.get('company', contact['company']),
        'notes': data.get('notes', contact['notes'])
    })
    
    return jsonify(contact)

@app.route('/api/contacts/<int:contact_id>', methods=['DELETE'])
def delete_contact(contact_id):
    """Delete a contact"""
    global crm_records
    contact = next((c for c in crm_records if c['id'] == contact_id), None)
    if not contact:
        return jsonify({'error': 'Contact not found'}), 404
    
    crm_records = [c for c in crm_records if c['id'] != contact_id]
    return jsonify({'message': 'Contact deleted'}), 200

@app.route('/api/contacts/search', methods=['GET'])
def search_contacts():
    """Search contacts by phone number"""
    phone = request.args.get('phone', '')
    if not phone:
        return jsonify([])
    
    normalized_search = normalize_phone(phone)
    matches = []
    
    for contact in crm_records:
        normalized_contact = normalize_phone(contact.get('phone', ''))
        # Check if phone numbers match (exact or last 10 digits)
        if normalized_search and normalized_contact:
            if normalized_search == normalized_contact:
                matches.append(contact)
            elif len(normalized_search) >= 10 and len(normalized_contact) >= 10:
                # Compare last 10 digits
                if normalized_search[-10:] == normalized_contact[-10:]:
                    matches.append(contact)
    
    return jsonify(matches)

@app.route('/api/contacts/by-phone/<path:phone>', methods=['GET'])
def get_contact_by_phone(phone):
    """Get contact by phone number (for screen pop) - returns all matches"""
    normalized_search = normalize_phone(phone)
    matches = []
    
    for contact in crm_records:
        normalized_contact = normalize_phone(contact.get('phone', ''))
        if normalized_search and normalized_contact:
            if normalized_search == normalized_contact:
                matches.append(contact)
            elif len(normalized_search) >= 10 and len(normalized_contact) >= 10:
                if normalized_search[-10:] == normalized_contact[-10:]:
                    matches.append(contact)
    
    if matches:
        # Return all matches - frontend will handle selection if multiple
        if len(matches) == 1:
            return jsonify(matches[0])  # Single match - return directly
        else:
            # Multiple matches - return array with metadata
            return jsonify({
                'multiple': True,
                'count': len(matches),
                'matches': matches
            })
    return jsonify({'error': 'Contact not found'}), 404

@app.route('/api/diagnostics', methods=['GET'])
def diagnostics():
    """Diagnostic endpoint to check system status"""
    return jsonify({
        'status': 'ok',
        'contacts_count': len(crm_records),
        'sdk_urls': [
            'https://cdn.prod.us.five9.net/stable/crm-sdk-lib/five9.crm.sdk.js',
            'https://app.five9.com/dev/sdk/crm/latest/js/five9.crm.sdk.js',
            'https://app.five9.com/dev/sdk/crm/js/five9.crm.sdk.js'
        ],
        'troubleshooting': {
            'check_browser_console': 'Open browser console (F12) to see detailed error messages',
            'check_cors': 'Ensure CORS is not blocking Five9 domains',
            'check_cookies': 'Enable third-party cookies for five9.com domains',
            'browser_extension': 'Install Five9 browser extension if required',
            'network_access': 'Verify network/firewall allows access to Five9 CDN'
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)

