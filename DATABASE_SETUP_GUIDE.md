# HEALTH CHAIN - Database Setup Guide

## Table of Contents
1. [Quick Setup](#quick-setup)
2. [JSON Database Setup](#json-database-setup)
3. [MongoDB Setup](#mongodb-setup)
4. [Sample Data Import](#sample-data-import)
5. [Troubleshooting](#troubleshooting)

---

## Quick Setup

### Minimum Requirements
- Python 3.7 or higher
- pip (Python package manager)
- At least 100 MB free disk space

### Installation Steps

1. **Install Python dependencies:**
```bash
pip install pandas matplotlib pymongo
```

2. **Run the application:**
```bash
python health_chain_mongodb.py
```

3. **Choose database at startup:**
```
Use MongoDB? (yes/no, default=no): no
```

The application will automatically create the JSON database on first run.

---

## JSON Database Setup

### Overview
The JSON database is ideal for:
- Development and testing
- Environments without MongoDB
- Simplicity and quick deployment
- Offline operation

### Automatic Setup
When you run the application for the first time:
1. Application checks for `health_chain_db.json`
2. If not found, it creates an empty database file
3. All records are stored in this file

### Manual Database Creation

To create an empty database manually:

```bash
# On Windows
echo [] > health_chain_db.json

# On Linux/Mac
echo "[]" > health_chain_db.json
```

### File Location
- **Default:** `health_chain_db.json` in the current directory
- To change location, edit the application:
```python
DB_FILE = "path/to/custom/location/health_chain_db.json"
```

### Database File Structure
```json
[
  {
    "beneficiary_id": "HC001",
    "name": "John Doe",
    "age": 28,
    "vaccine_type": "COVID-19",
    "dose_number": 1,
    "vaccination_date": "2026-01-05",
    "next_due_date": "2026-02-05"
  },
  ...
]
```

### Backup & Restore

**Backup:**
```bash
# Create a backup copy
cp health_chain_db.json health_chain_db_backup_2026-03-26.json
```

**Restore:**
```bash
# Restore from backup
cp health_chain_db_backup_2026-03-26.json health_chain_db.json
```

### Data Export
To export data from JSON:
```bash
# View records (Windows PowerShell)
Get-Content health_chain_db.json

# View records (Linux/Mac)
cat health_chain_db.json

# Pretty print (Windows PowerShell)
Get-Content health_chain_db.json | python -m json.tool

# Pretty print (Linux/Mac)
cat health_chain_db.json | python3 -m json.tool
```

---

## MongoDB Setup

### Installation

#### Option 1: MongoDB Community Edition (Recommended)

**Windows:**
1. Download from: https://www.mongodb.com/try/download/community
2. Run installer and follow setup wizard
3. Select "Install MongoDB as a Service" in setup
4. Verify installation:
```bash
mongod --version
```

**Linux (Ubuntu/Debian):**
```bash
# Import GPG key
wget -qO - https://www.mongodb.org/static/pgp/server-5.0.asc | sudo apt-key add -

# Add repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/5.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-5.0.list

# Install MongoDB
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start service
sudo systemctl start mongod
sudo systemctl enable mongod
```

**macOS (Homebrew):**
```bash
brew tap mongodb/brew
brew install mongodb-community

# Start service
brew services start mongodb-community
```

#### Option 2: MongoDB Atlas (Cloud)

1. Create account at https://www.mongodb.com/cloud/atlas
2. Create a free cluster
3. Get connection string from Atlas dashboard
4. Update connection string in application:
```python
# In health_chain_mongodb.py
connection_string = "mongodb+srv://<username>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority"
```

### Verify Installation

```bash
# Connect to MongoDB console
mongosh
# or for older versions:
mongo

# In MongoDB console
db.version()
# Should show version number
```

### Configure for Health Chain

#### Default Configuration
The application uses:
- **Server:** localhost:27017
- **Database:** health_chain
- **Collection:** vaccinations

#### Custom Configuration
Edit `health_chain_mongodb.py`:
```python
# Find this section:
def _init_database(self, use_mongodb: bool) -> DatabaseInterface:
    if use_mongodb and MONGODB_AVAILABLE:
        try:
            # Modify these parameters:
            connection_string = "mongodb://your_server:27017/"
            db_name = "your_database_name"
            collection_name = "your_collection_name"
            return MongoDBConnection(connection_string, db_name, collection_name)
```

### Create Database & Collection

#### Using MongoDB Console

1. Open MongoDB shell:
```bash
mongosh
```

2. Run commands:
```javascript
// Switch to health_chain database
use health_chain

// Create collection
db.createCollection("vaccinations")

// Create indexes
db.vaccinations.createIndex({ "beneficiary_id": 1 }, { unique: true })
db.vaccinations.createIndex({ "name": 1 })
db.vaccinations.createIndex({ "vaccination_date": 1 })
db.vaccinations.createIndex({ "vaccine_type": 1 })

// Verify creation
show collections
```

#### Using Python Script

```python
from pymongo import MongoClient

# Connect
client = MongoClient("mongodb://localhost:27017/")
db = client["health_chain"]
collection = db["vaccinations"]

# Create indexes
collection.create_index("beneficiary_id", unique=True)
collection.create_index("name")
collection.create_index("vaccination_date")
collection.create_index("vaccine_type")

print("Database and collection created successfully!")
```

### Connection Troubleshooting

**Test MongoDB Connection:**

```python
# test_mongo_connection.py
from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    print("✓ MongoDB connection successful!")
    print(f"Server version: {client.server_info()['version']}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

Run test:
```bash
python test_mongo_connection.py
```

---

## Sample Data Import

### Option 1: Using Application Menu

1. Run the application:
```bash
python health_chain_mongodb.py
```

2. Select database type (JSON or MongoDB)

3. From main menu, select: **11. Load Sample Data**

4. Confirm: ~20 sample records will be loaded

### Option 2: Manual Import (MongoDB)

#### Using mongoimport

```bash
# Import from sample_data_mongodb.json
mongoimport --db health_chain \
            --collection vaccinations \
            --file sample_data_mongodb.json \
            --jsonArray
```

#### Using Python Script

Create `import_sample_data.py`:
```python
from pymongo import MongoClient
import json

client = MongoClient("mongodb://localhost:27017/")
db = client["health_chain"]
collection = db["vaccinations"]

# Load sample data
with open("sample_data_mongodb.json", "r") as f:
    data = json.load(f)
    records = data["records"]

# Clear existing records (optional)
# collection.delete_many({})

# Insert records
result = collection.insert_many(records)
print(f"Inserted {len(result.inserted_ids)} records")
```

Run:
```bash
python import_sample_data.py
```

### Option 3: Manual Import (JSON)

1. Ensure `health_chain_db.json` exists in your working directory

2. Copy sample records into the file (or create from sample):
```bash
# Windows
copy sample_data_mongodb.json health_chain_db.json

# Linux/Mac
cp sample_data_mongodb.json health_chain_db.json
```

3. Run the application - it will automatically detect existing records

---

## Data Validation

### Verify Import Success

#### Using Application

1. Start the application
2. Select option **2. View All Records**
3. Should see 20 sample records

#### Using MongoDB Console

```bash
mongosh

# In shell:
use health_chain
db.vaccinations.countDocuments()  # Should return 20
db.vaccinations.find().pretty()   # Display all records
```

#### Using Python

```python
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
collection = client["health_chain"]["vaccinations"]

count = collection.count_documents({})
print(f"Total records: {count}")

# Show first record
first = collection.find_one()
print(f"Sample record: {first}")
```

---

## Troubleshooting

### JSON Database Issues

#### Problem: "health_chain_db.json" not found
**Solution:**
- Create empty database: `echo [] > health_chain_db.json`
- Or run application and select option 11 to load sample data

#### Problem: Corruption in JSON file
**Solution:**
```bash
# Restore from backup
cp health_chain_db_backup.json health_chain_db.json

# Or recreate empty
echo [] > health_chain_db.json
```

#### Problem: Permission denied
**Solution:**
```bash
# Windows (Run as Administrator)
# Linux/Mac
chmod 644 health_chain_db.json
```

---

### MongoDB Connection Issues

#### Problem: "Connection refused"
**Solution:**
```bash
# Check if MongoDB is running
# Windows
tasklist | findstr mongod

# Linux/Mac
pgrep mongod

# Start MongoDB service
# Windows: Services > MongoDB > Start
# Linux
sudo systemctl start mongod

# macOS
brew services start mongodb-community
```

#### Problem: "Authentication failed"
**Solution:**
- Verify username and password
- Check connection string format:
```
mongodb://username:password@hostname:port/database
```

#### Problem: "Server not available"
**Solution:**
- Verify MongoDB server is running: `mongosh`
- Check firewall settings
- Verify connection string (default: `mongodb://localhost:27017/`)

#### Problem: "Database already exists"
**Solution:**
- This is normal - MongoDB auto-creates if needed
- Continue with normal operation

---

### Performance Issues

#### Slow record retrieval
```python
# Add index to database
collection.create_index("beneficiary_id")
collection.create_index("vaccination_date")
collection.create_index("vaccine_type")
```

#### Memory usage high with large datasets
- Use JSON database for smaller datasets (<500 records)
- Remove old records in MongoDB:
```javascript
db.vaccinations.deleteMany({
  "vaccination_date": {
    $lt: "2020-01-01"
  }
})
```

---

## Database Switching

### From JSON to MongoDB

1. Export from JSON database:
```python
import json
with open("health_chain_db.json", "r") as f:
    records = json.load(f)
    
with open("backup_records.json", "w") as f:
    json.dump(records, f)
```

2. Start application and select MongoDB

3. Run option 11 to load sample data (or import from backup)

### From MongoDB to JSON

1. Export from MongoDB:
```python
from pymongo import MongoClient
import json

client = MongoClient()
records = list(client["health_chain"]["vaccinations"].find({}, {"_id": 0}))

with open("health_chain_db.json", "w") as f:
    json.dump(records, f)
```

2. Start application and select JSON option

---

## Backup & Disaster Recovery

### MongoDB Backup

#### Method 1: Using mongodump
```bash
mongodump --db health_chain --out ./backups/
```

#### Method 2: Using MongoDB Atlas Backup
- Automatic daily backups included
- Manual backup via Atlas console
- Point-in-time recovery available

### MongoDB Restore

#### Method 1: Using mongorestore
```bash
mongorestore --db health_chain ./backups/health_chain/
```

### Regular Backup Schedule

**Recommended:**
- JSON database: Daily backup (manual or automated)
- MongoDB: Atlas automatic backups or weekly mongodump
- Keep backups for at least 30 days

**Linux cron job example:**
```bash
# Edit crontab
crontab -e

# Add this line (backup daily at 2 AM)
0 2 * * * mongodump --db health_chain --out /backup/health_chain_$(date +\%Y\%m\%d)/
```

---

## Security Considerations

### JSON Database
- Store in secure location with restricted permissions
- Encrypt at rest (OS-level encryption recommended)
- Regular backups to secure location

### MongoDB
- Enable authentication:
```javascript
use admin
db.createUser({
  user: "healthchain_user",
  pwd: "strong_password_here",
  roles: [
    { role: "readWrite", db: "health_chain" }
  ]
})
```

- Restrict network access with firewall
- Use MongoDB Atlas with IP whitelist
- Consider SSL/TLS encryption for remote connections

### Application Data
- Avoid sharing database files
- Secure backups with passwords
- Use VPN for remote MongoDB connections

---

## Version Information

- **Application:** Health Chain v1.0
- **Database Support:** JSON (built-in), MongoDB 3.6+
- **PyMongo Version:** 4.0+
- **Python:** 3.7+

---

## Support & Documentation

- **SRS Document:** See `SRS_HEALTH_CHAIN.md`
- **Sample Data:** `sample_data_mongodb.json`
- **MongoDB Docs:** https://docs.mongodb.com
- **PyMongo Docs:** https://pymongo.readthedocs.io

---

**Last Updated:** March 26, 2026  
**Document Version:** 1.0
