# Architecture & Design Guide

## System Architecture

### Multi-Agent System Design

```
┌─────────────────────────────────────────────────────────────┐
│                   Booking Orchestrator                       │
│          (Coordinates all agent interactions)                │
└──────────────┬──────────────────────────────────────────────┘
               │
       ┌───────┼───────┬────────────┬──────────────┐
       │       │       │            │              │
       ▼       ▼       ▼            ▼              ▼
   ┌────┐ ┌────────┐ ┌────────┐ ┌────────┐  ┌─────────┐
   │User│ │Booking │ │Carrier │ │   TMS  │  │  Audit  │
   │Proxy│ │Manager │ │  API   │ │ Agent  │  │ Logger  │
   └────┘ └────────┘ └────────┘ └────────┘  └─────────┘
    Input  Validation  Slots      Update       Logging
  Handling & Logic    Query       Systems
```

### Agent Responsibilities

#### 1. User Proxy Agent
- **Purpose**: Entry point for booking requests
- **Responsibilities**:
  - Receive booking requests
  - Validate input format
  - Route to appropriate agents
  - Provide human feedback (if needed)
- **Key Methods**:
  - `process_request()` - Handle incoming requests
  - `validate_input()` - Check data format

#### 2. Booking Manager Agent
- **Purpose**: Central booking orchestration
- **Responsibilities**:
  - Coordinate slot retrieval
  - Validate carrier selection
  - Manage booking confirmation flow
  - Error handling and retries
- **Key Methods**:
  - `validate_carrier_selection()` - Verify carrier data
  - `orchestrate_booking()` - Main booking workflow
  - `handle_errors()` - Exception management

#### 3. Carrier API Agent
- **Purpose**: External carrier integration
- **Responsibilities**:
  - Query available slots
  - Confirm booking requests
  - Handle API errors
  - Provide rate limiting
- **Key Methods**:
  - `get_available_slots()` - Retrieve slot options
  - `confirm_booking()` - Reserve time slot
  - `retry_logic()` - Automatic retry on failure

#### 4. TMS Integration Agent
- **Purpose**: ERP/TMS system synchronization
- **Responsibilities**:
  - Update booking status
  - Retrieve shipment data
  - Log events
  - Ensure data consistency
- **Key Methods**:
  - `update_booking_status()` - Sync TMS
  - `log_event()` - Record action
  - `verify_update()` - Confirm success

#### 5. Audit Logger Agent
- **Purpose**: Compliance and traceability
- **Responsibilities**:
  - Record all events
  - Maintain immutable log
  - Export audit trail
  - Compliance reporting
- **Key Methods**:
  - `log_entry()` - Add event
  - `generate_audit_report()` - Create report

## Data Flow

### Input Processing
```
Carrier Selection Input
         │
         ▼
    ┌─────────────┐
    │   Validate  │
    │   Input     │
    └──────┬──────┘
           │
           ├─ Invalid ──→ Error Logging
           │
           └─ Valid ────▶ Extract Fields
                             │
                             ▼
                    ┌──────────────────┐
                    │ Extract Required │
                    │ Fields:          │
                    │ - VBELN          │
                    │ - shipment_id    │
                    │ - carrier_id     │
                    │ - service_level  │
                    └──────┬───────────┘
```

### Booking Process Flow
```
Load Input Data
    │
    ▼
┌─────────────────────┐
│ Validate Selection  │──NG──→ Log Error
└────────┬────────────┘
         │ OK
         ▼
┌─────────────────────┐
│ Query Slots from    │──Fail──→ Retry Logic
│ Carrier API         │
└────────┬────────────┘
         │ Success
         ▼
┌─────────────────────┐
│ Select Best Slot    │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│ Confirm with        │──Reject──→ Select Alt
│ Carrier             │              Slot
└────────┬────────────┘
         │ Confirmed
         ▼
┌─────────────────────┐
│ Update TMS Status   │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│ Generate Output     │
│ & Save Files        │
└────────┬────────────┘
         │
         ▼
    Return Result
```

## Key Design Patterns

### 1. Agent Pattern
Each agent has a specific role and responsibility:
```python
class Agent:
    def __init__(self, name, role):
        self.name = name
        self.role = role
    
    def process(self, data):
        # Validate input for agent's role
        # Execute agent's responsibility
        # Return output for next agent
        pass
```

### 2. Error Handling Pattern
Graceful degradation with logging:
```python
try:
    result = api_call()
except Exception as e:
    log_error(e)
    result = fallback_option()
    return result
```

### 3. Data Validation Pattern
Strict validation at agent boundaries:
```python
def validate(data):
    required_fields = ['field1', 'field2']
    for field in required_fields:
        if field not in data:
            raise ValidationError(f"Missing {field}")
    return True
```

## Integration Points

### 1. Upstream Integration
- **Source**: Carrier Selector Agent
- **Data**: `carrier_selection_output.json`
- **Fields Expected**:
  - VBELN (Sales Document)
  - shipment_id
  - selected_carrier
  - service_level
  - validation_status

### 2. Downstream Integration
- **Destination**: Load Tender Agent
- **Data**: `booking_confirmation_output.json`
- **Fields Provided**:
  - VBELN
  - shipment_id
  - carrier_id
  - booking_reference
  - slot_time
  - status

### 3. System Integration
- **TMS**: Updates booking status
- **ERP**: Retrieves shipment data
- **Carrier APIs**: Books slots
- **Audit System**: Logs events

## Performance Optimization

### 1. Caching Strategy
```python
# Cache available slots to reduce API calls
slot_cache = {}
cache_ttl = 300  # 5 minutes
```

### 2. Parallel Processing
```python
# Query multiple carriers in parallel
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor() as executor:
    futures = [
        executor.submit(query_slots, carrier)
        for carrier in carriers
    ]
```

### 3. Batch Processing
```python
# Process multiple bookings in batches
batch_size = 10
for i in range(0, len(bookings), batch_size):
    batch = bookings[i:i+batch_size]
    process_batch(batch)
```

## Security Considerations

### 1. API Key Management
- Store in environment variables
- Never commit to version control
- Rotate regularly

### 2. Input Validation
- Sanitize all inputs
- Validate data types
- Check constraints

### 3. Error Handling
- Don't expose sensitive data
- Log errors securely
- Implement rate limiting

## Testing Strategy

### Unit Tests
Test individual agent functions:
```python
def test_validate_carrier_selection():
    valid_data = {...}
    assert validate(valid_data) == True
```

### Integration Tests
Test agent interactions:
```python
def test_booking_workflow():
    result = orchestrator.process_booking()
    assert result['status'] == 'Confirmed'
```

### Mock Testing
Test without real APIs:
```python
def test_with_mock_api():
    api = MockCarrierAPI()
    result = api.confirm_booking(...)
    assert result['success'] == True
```

## Scalability Considerations

### 1. Load Distribution
- Use async processing for I/O
- Implement connection pooling
- Queue long-running tasks

### 2. Database Design
- Index frequently queried fields
- Archive old records
- Implement partitioning

### 3. Monitoring
- Track agent execution times
- Monitor API response times
- Alert on failures

## Future Enhancements

1. **Machine Learning Integration**
   - Predictive slot selection
   - Carrier performance prediction
   - Cost optimization

2. **Real-time Notifications**
   - Email/SMS alerts
   - Dashboard updates
   - Exception notifications

3. **Advanced Error Recovery**
   - Automatic failover to backup carriers
   - Dynamic rerouting
   - Predictive error prevention

4. **Analytics & Insights**
   - Booking trend analysis
   - Carrier performance metrics
   - Cost analytics

## References

- AutoGen Documentation: https://microsoft.github.io/autogen/
- Python asyncio: https://docs.python.org/3/library/asyncio.html
- REST API Best Practices: https://restfulapi.net/
