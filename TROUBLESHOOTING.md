# Five9 SDK Loading Troubleshooting Guide

If you're seeing "SDK Load Error", follow these steps to diagnose and fix the issue.

## Quick Diagnostics

1. **Open Browser Console** (F12 or Ctrl+Shift+I)
   - Look for error messages related to SDK loading
   - Check the Network tab to see if SDK requests are being blocked

2. **Click "Test SDK" Button**
   - Located in the header next to the status indicator
   - This will test all SDK URLs and provide detailed feedback

## Common Issues and Solutions

### 1. CORS (Cross-Origin Resource Sharing) Errors

**Symptoms:**
- Console shows "CORS policy" errors
- Network tab shows failed requests with CORS errors

**Solutions:**
- Ensure your Flask app allows requests from Five9 domains
- Check if your browser is blocking third-party scripts
- Try accessing the SDK URL directly in a new browser tab

### 2. Network/Firewall Blocking

**Symptoms:**
- SDK URLs fail to load
- Network tab shows "Failed to fetch" or timeout errors

**Solutions:**
- Verify your network allows access to:
  - `cdn.prod.us.five9.net`
  - `app.five9.com`
- Check corporate firewall/proxy settings
- Try from a different network

### 3. Browser Settings

**Symptoms:**
- SDK loads but doesn't initialize
- Console shows "NFive9 is undefined"

**Solutions:**

#### Chrome/Edge:
1. Go to Settings > Privacy and Security > Cookies and other site data
2. Disable "Block third-party cookies" OR add exceptions:
   - `[*.]five9.com`
   - `[*.]five9.eu`
   - `https://app.five9.com`
   - `https://cdn.prod.us.five9.net`

3. Disable Third-Party Storage Partitioning:
   - Navigate to `chrome://flags/#third-party-storage-partitioning`
   - Set to "Disabled"
   - Relaunch browser

#### Firefox:
1. Go to Settings > Privacy & Security
2. Under "Cookies and Site Data", select "Accept cookies and site data from websites"
3. Add exceptions for Five9 domains

### 4. Browser Extension Required

**Symptoms:**
- SDK loads but softphone doesn't work
- Console shows extension-related errors

**Solutions:**
- Install Five9 Browser Extension:
  - Chrome: https://chrome.google.com/webstore/detail/five9-softphone-extension/ngfbofmmhadhjnlodckfafckdhmlcpeh
  - Firefox: Check Five9 documentation for Firefox extension

### 5. SDK URL Issues

**Symptoms:**
- All SDK URLs fail to load
- 404 or 403 errors in console

**Solutions:**
- Verify SDK URLs are correct (check Five9 documentation for latest URLs)
- Try accessing URLs directly in browser
- Check if your Five9 account has SDK access enabled

## Fallback Mechanism

The application includes a fallback mechanism that uses the `postMessage` API directly if the SDK fails to load. This allows basic communication with the Five9 ADT iframe even without the SDK.

### How It Works:
- The app listens for `postMessage` events from the Five9 iframe
- It handles call events (callAccepted, callStarted, callEnded)
- It triggers screen pop based on phone numbers in the messages

### Limitations:
- Some advanced SDK features may not be available
- Screen pop may work but with limited data

## Manual Testing

### Test SDK URL Accessibility:

1. Open browser console
2. Run this command:
```javascript
fetch('https://cdn.prod.us.five9.net/stable/crm-sdk-lib/five9.crm.sdk.js', {method: 'HEAD'})
  .then(() => console.log('✓ URL accessible'))
  .catch(err => console.error('✗ URL failed:', err));
```

### Test SDK Loading:

1. Open browser console
2. Run this command:
```javascript
const script = document.createElement('script');
script.src = 'https://cdn.prod.us.five9.net/stable/crm-sdk-lib/five9.crm.sdk.js';
script.onload = () => console.log('✓ SDK loaded, checking NFive9...', typeof NFive9);
script.onerror = () => console.error('✗ SDK failed to load');
document.head.appendChild(script);
```

### Check if SDK is Available:

```javascript
console.log('NFive9:', typeof NFive9);
console.log('NCrmSdk:', typeof NFive9?.NCrmSdk);
```

## Getting Help

If none of these solutions work:

1. **Check Browser Console**: Look for specific error messages
2. **Check Network Tab**: See which requests are failing and why
3. **Contact Five9 Support**: They can help with:
   - SDK access permissions
   - Account configuration
   - Latest SDK URLs
   - Browser extension issues

## Diagnostic Endpoint

The application includes a diagnostic endpoint:

```
GET /api/diagnostics
```

This returns information about:
- System status
- Available SDK URLs
- Troubleshooting tips

## Current Implementation

The application tries multiple SDK URLs in order:
1. `https://cdn.prod.us.five9.net/stable/crm-sdk-lib/five9.crm.sdk.js` (Primary)
2. `https://app.five9.com/dev/sdk/crm/latest/js/five9.crm.sdk.js` (Fallback 1)
3. `https://app.five9.com/dev/sdk/crm/js/five9.crm.sdk.js` (Fallback 2)

If all fail, it falls back to using `postMessage` API directly.


