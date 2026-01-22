# API Documentation

## Overview
This document describes the APIs and interfaces used by the Booking Agent.

---

## Table of Contents
1. [Input API](#input-api)
2. [Output API](#output-api)
3. [Mock Carrier API](#mock-carrier-api)
4. [TMS Integration API](#tms-integration-api)
5. [Error Handling](#error-handling)
6. [Response Codes](#response-codes)

---

## Input API

### Endpoint: Carrier Selection Input
**Location**: `data/inputs/carrier_selection.json`

**Format**: JSON

**Required Fields**:

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| VBELN | object | Sales Document Number | {"value": "450987"} |
| shipment_id | object | Internal Shipment ID | {"value": "SHP-20251127-001"} |
| selected_carrier | object | Selected Carrier ID | {"value": "CAR-DELTA"} |
| carrier_rating | object | Carrier Rating | {"value": 4.7} |
| cost_estimate | object | Estimated Cost | {"value": 1200.5} |
| service_level | object | Service Level | {"value": "Express"} |
| validation_status | object | Validation Result | {"value": "Passed"} |
| timestamp | object | Processing Timestamp | {"value": "2025-11-27T11:51:03.283181"} |

**Example Request**:
```json
{
    "VBELN": {
        "value": "450987",
        "description": "Sales Document Number"
    },
    "shipment_id": {
        "value": "SHP-20251127-001",
        "description": "Internal Shipment Identifier"
    },
    "selected_carrier": {
        "value": "CAR-DELTA",
        "description": "Chosen Carrier"
    },
    "carrier_rating": {
        "value": 4.7,
        "description": "Carrier Performance Rating"
    },
    "cost_estimate": {
        "value": 1200.5,
        "description": "Estimated Freight Cost"
    },
    "service_level": {
        "value": "Express",
        "description": "Service Level Selected"
    },
    "validation_status": {
        "value": "Passed",
        "description": "Validation Check Status"
    },
    "timestamp": {
        "value": "2025-11-27T11:51:03.283181",
        "description": "Processing Timestamp"
    }
}
```

**Validation Rules**:
- `validation_status` must be "Passed"
- `selected_carrier` must not be empty
- `shipment_id` must follow format: SHP-YYYYMMDD-XXX
- All required fields must be present

---

## Output API

### Endpoint: Booking Confirmation Output
**Location**: `data/outputs/booking_output.json`

**Format**: JSON

**Response Fields**:

| Field | Type | Description | Format |
|-------|------|-------------|--------|
| VBELN | object | Sales Document Number | From input |
| shipment_id | object | Shipment ID | From input |
| carrier_id | object | Booked Carrier | From selected_carrier |
| booking_reference | object | Booking Reference | BKG-XXXXXX |
| slot_time | object | Confirmed Time Slot | ISO 8601 with Z |
| status | object | Booking Status | "Confirmed" \| "Failed" |
| timestamp | object | Booking Timestamp | ISO 8601 with Z |

**Example Response**:
```json
{
    "VBELN": {
        "value": "450987",
        "description": "Sales Document Number"
    },
    "shipment_id": {
        "value": "SHP-20251127-001",
        "description": "Internal Shipment Identifier"
    },
    "carrier_id": {
        "value": "CAR-DELTA",
        "description": "Carrier Identifier"
    },
    "booking_reference": {
        "value": "BKG-789654",
        "description": "Booking Reference Number"
    },
    "slot_time": {
        "value": "2025-11-28T09:00:00Z",
        "description": "Confirmed Slot Time"
    },
    "status": {
        "value": "Confirmed",
        "description": "Booking Status"
    },
    "timestamp": {
        "value": "2025-11-27T11:51:03.283294Z",
        "description": "Processing Timestamp"
    }
}
```

### Endpoint: Booking Activity Log
**Location**: `data/outputs/booking_log.json`

**Format**: JSON

**Response Fields**:

| Field | Type | Description |
|-------|------|-------------|
| booking_id | string | Booking Reference |
| shipment_id | string | Shipment ID |
| created_at | string | Log Creation Timestamp |
| events | array | Array of log events |

**Event Structure**:
```json
{
    "timestamp": "2025-11-27T11:51:03.283181Z",
    "event_type": "BOOKING_INITIATED",
    "details": "Event description",
    "booking_reference": "BKG-789654"
}
```

**Example Response**:
```json
{
    "booking_id": "BKG-789654",
    "shipment_id": "SHP-20251127-001",
    "created_at": "2025-11-27T11:51:03.283294Z",
    "events": [
        {
            "timestamp": "2025-11-27T11:51:03.283181Z",
            "event_type": "CARRIER_SELECTION_LOADED",
            "details": "Carrier selection data retrieved successfully",
            "booking_reference": null
        },
        {
            "timestamp": "2025-11-27T11:51:03.350000Z",
            "event_type": "VALIDATION_PASSED",
            "details": "Carrier selection validation successful",
            "booking_reference": null
        },
        {
            "timestamp": "2025-11-27T11:51:04.100000Z",
            "event_type": "SLOTS_RETRIEVED",
            "details": "Retrieved 3 available slots",
            "booking_reference": null
        },
        {
            "timestamp": "2025-11-27T11:51:04.500000Z",
            "event_type": "SLOT_SELECTED",
            "details": "Slot selected: 2025-11-28T09:00:00Z",
            "booking_reference": null
        },
        {
            "timestamp": "2025-11-27T11:51:05.200000Z",
            "event_type": "BOOKING_CONFIRMED",
            "details": "Booking confirmed with reference: BKG-789654",
            "booking_reference": "BKG-789654"
        },
        {
            "timestamp": "2025-11-27T11:51:05.800000Z",
            "event_type": "TMS_UPDATED",
            "details": "TMS booking status updated successfully",
            "booking_reference": "BKG-789654"
        },
        {
            "timestamp": "2025-11-27T11:51:06.200000Z",
            "event_type": "BOOKING_COMPLETED",
            "details": "Booking process completed successfully",
            "booking_reference": "BKG-789654"
        }
    ]
}
```

---

## Mock Carrier API

### Class: MockCarrierAPI

#### Method: get_available_slots()
**Purpose**: Retrieve available time slots for a carrier

**Signature**:
```python
def get_available_slots(self, carrier_id: str) -> Dict[str, Any]
```

**Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| carrier_id | string | Carrier identifier (e.g., "CAR-DELTA") |

**Response**:
```json
{
    "success": true,
    "carrier_id": "CAR-DELTA",
    "available_slots": [
        "2025-11-28T09:00:00Z",
        "2025-11-28T14:00:00Z",
        "2025-11-29T10:00:00Z"
    ],
    "status": "OK"
}
```

**Error Response**:
```json
{
    "success": false,
    "error": "Carrier CAR-UNKNOWN not found",
    "status": "NOT_FOUND"
}
```

#### Method: confirm_booking_slot()
**Purpose**: Confirm a booking slot with the carrier

**Signature**:
```python
def confirm_booking_slot(
    self,
    carrier_id: str,
    shipment_id: str,
    slot_time: str
) -> Dict[str, Any]
```

**Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| carrier_id | string | Carrier ID |
| shipment_id | string | Shipment ID |
| slot_time | string | Selected time slot (ISO 8601) |

**Response**:
```json
{
    "success": true,
    "booking_reference": "BKG-123456",
    "carrier_id": "CAR-DELTA",
    "slot_time": "2025-11-28T09:00:00Z",
    "status": "Confirmed"
}
```

**Error Response**:
```json
{
    "success": false,
    "error": "Slot no longer available",
    "status": "ERROR"
}
```

#### Method: update_tms_booking_status()
**Purpose**: Update booking status in TMS

**Signature**:
```python
def update_tms_booking_status(
    self,
    booking_reference: str,
    status: str,
    shipment_id: str
) -> Dict[str, Any]
```

**Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| booking_reference | string | Booking reference |
| status | string | New status ("Confirmed", "Failed", etc.) |
| shipment_id | string | Shipment ID |

**Response**:
```json
{
    "success": true,
    "message": "TMS updated successfully",
    "booking_reference": "BKG-789654",
    "new_status": "Confirmed"
}
```

---

## TMS Integration API

### Booking Status Endpoint
**Purpose**: Update and retrieve booking status in TMS

**Update Status**:
```
POST /bookings/{booking_reference}/status
Content-Type: application/json

{
    "status": "Confirmed",
    "shipment_id": "SHP-20251127-001",
    "carrier_id": "CAR-DELTA",
    "slot_time": "2025-11-28T09:00:00Z"
}
```

**Response**:
```json
{
    "success": true,
    "booking_reference": "BKG-789654",
    "status": "Confirmed",
    "updated_at": "2025-11-27T11:51:05.800000Z"
}
```

---

## Error Handling

### Exception Hierarchy

```
Exception
├── ValidationError
│   ├── MissingFieldError
│   ├── InvalidFormatError
│   └── DataConsistencyError
├── APIError
│   ├── ConnectionError
│   ├── TimeoutError
│   ├── RateLimitError
│   └── AuthenticationError
└── ProcessingError
    ├── BookingFailedError
    ├── SlotUnavailableError
    └── TMSUpdateError
```

### Error Handling Pattern

```python
try:
    result = booking_agent.process_booking()
except ValidationError as e:
    log_error("Validation failed", e)
    # Handle validation error
except APIError as e:
    log_error("API call failed", e)
    # Implement retry logic
except ProcessingError as e:
    log_error("Processing failed", e)
    # Escalate to operator
```

---

## Response Codes

### Success Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created |
| 202 | Accepted | Request accepted for processing |

### Client Error Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 400 | Bad Request | Invalid input format |
| 401 | Unauthorized | API key invalid |
| 403 | Forbidden | Access denied |
| 404 | Not Found | Carrier/slot not found |
| 409 | Conflict | Slot already booked |
| 422 | Unprocessable Entity | Validation failed |

### Server Error Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 500 | Server Error | Internal error |
| 502 | Bad Gateway | API unavailable |
| 503 | Service Unavailable | Service down |
| 504 | Gateway Timeout | Request timeout |

---

## Rate Limiting

### Request Limits
- Default: 100 requests/minute
- Burst: 10 requests/second
- Per carrier: 50 requests/minute

### Rate Limit Headers
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1234567890
```

---

## Versioning

### API Version: 1.0.0
- Date: 2025-11-27
- Status: Production

### Changelog
- v1.0.0 (2025-11-27): Initial release
- v1.1.0 (planned): Batch booking support
- v2.0.0 (planned): Real-time slot updates

---

## Examples

### Complete Workflow Example

**1. Input Request**:
```json
{
    "VBELN": {"value": "450987"},
    "shipment_id": {"value": "SHP-20251127-001"},
    "selected_carrier": {"value": "CAR-DELTA"},
    "service_level": {"value": "Express"},
    "validation_status": {"value": "Passed"},
    "timestamp": {"value": "2025-11-27T11:51:03Z"}
}
```

**2. Query Slots**:
```
GET /carriers/CAR-DELTA/slots
Response: ["2025-11-28T09:00:00Z", "2025-11-28T14:00:00Z"]
```

**3. Confirm Booking**:
```
POST /bookings/confirm
{
    "carrier_id": "CAR-DELTA",
    "shipment_id": "SHP-20251127-001",
    "slot_time": "2025-11-28T09:00:00Z"
}
Response: {"booking_reference": "BKG-789654", "status": "Confirmed"}
```

**4. Update TMS**:
```
POST /bookings/BKG-789654/status
{
    "status": "Confirmed",
    "shipment_id": "SHP-20251127-001"
}
Response: {"success": true, "status": "Confirmed"}
```

**5. Output**:
```json
{
    "carrier_id": {"value": "CAR-DELTA"},
    "booking_reference": {"value": "BKG-789654"},
    "slot_time": {"value": "2025-11-28T09:00:00Z"},
    "status": {"value": "Confirmed"}
}
```

---

## Support

For API support:
- Email: api-support@example.com
- Documentation: https://api-docs.example.com
- Status Page: https://status.example.com
