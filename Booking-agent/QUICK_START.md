# Quick Start - File Upload Feature

## 🎯 What's New

Your Streamlit app now has **TWO ways** to create bookings:

### **Option 1: Form Input (Tab 1)**
- Quick pre-filled form
- Great for testing
- Click "🚀 Process Booking"

### **Option 2: Upload Files (Tab 2)** ⭐ NEW
- Upload your own JSON files
- Supports required + optional files
- Perfect for custom data

---

## 📁 How to Use File Upload

### **Step-by-Step:**

1. **Go to:** `http://localhost:8501`
2. **Click:** "📝 New Booking" in sidebar
3. **Click:** "📁 Upload Files" tab (on the right)
4. **Upload:** Your `carrier_selection.json` file
5. **Click:** "🚀 Process Booking with Uploaded Files"
6. **View:** Results displayed instantly
7. **Download:** Your booking JSON

---

## 📋 Sample Files Provided

You have **3 sample files** ready to use in the project root:

```
✅ sample_carrier_selection.json    (REQUIRED)
✅ sample_carrier_master.json       (Optional)
✅ sample_tms_booking_table.json    (Optional)
```

### **To Use Samples:**
1. Download from the project folder
2. Rename removing "sample_" prefix:
   - `sample_carrier_selection.json` → `carrier_selection.json`
3. Upload via the web app

---

## 📊 JSON File Structure

All files must use this format:

```json
{
  "field_name": {
    "value": "actual_value",
    "description": "field description"
  }
}
```

### **carrier_selection.json** (Required Fields):
```json
{
  "VBELN": {"value": "450987", "description": "Sales doc number"},
  "shipment_id": {"value": "SHP-001", "description": "Shipment ID"},
  "selected_carrier": {"value": "CAR-DELTA", "description": "Carrier"},
  "carrier_rating": {"value": 4.7, "description": "Rating"},
  "cost_estimate": {"value": 1200.5, "description": "Cost"},
  "service_level": {"value": "Express", "description": "Service level"}
}
```

### **SCMTMS_carrier_master.json** (Optional):
```json
{
  "carriers": [
    {
      "carrier_id": "CAR-DELTA",
      "name": "Delta Logistics",
      "rating": 4.7,
      "available_slots": ["2025-11-28T09:00:00Z"]
    }
  ]
}
```

### **SCMTMS_booking_table.json** (Optional):
```json
{
  "bookings": [
    {
      "booking_id": "BKG-161688",
      "carrier_id": "CAR-DELTA",
      "status": "Confirmed"
    }
  ]
}
```

---

## ✅ What Happens After Upload

1. ✅ Your files are saved to `data/inputs/` and `data/Data_Sources/`
2. ✅ Booking is processed through 8 steps
3. ✅ Booking reference generated (e.g., `BKG-161688`)
4. ✅ Results displayed with JSON viewer
5. ✅ Download button appears
6. ✅ Audit trail created

---

## 🔍 Check Results

After uploading, view your booking in two places:

1. **Immediately:** On the "📝 New Booking" page (results below upload)
2. **Later:** Go to "📊 Booking Status" page to see all bookings
3. **Full Details:** "📋 Audit Log" page shows all events with timestamps

---

## ❌ Troubleshooting

| Problem | Solution |
|---------|----------|
| "Invalid JSON" error | Use a JSON validator to check your file |
| Upload button missing | Refresh browser (F5) |
| File won't upload | Ensure it's a .json file (not .txt) |
| Booking failed | Check carrier_selection.json has all fields |

---

## 📚 Documentation

For more details, see:
- **FILE_UPLOAD_GUIDE.md** - Complete guide with examples
- **README.md** - Full project documentation
- **IMPLEMENTATION.md** - Technical implementation details

---

**Status:** ✅ Ready to use!  
**App Running At:** http://localhost:8501  
**Version:** 1.0  
**Last Updated:** December 22, 2025
