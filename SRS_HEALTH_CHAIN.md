# HEALTH CHAIN - Digital Vaccination & Immunization Tracker
## Software Requirements Specification (SRS) v1.0

**Document Version:** 1.0  
**Last Updated:** March 26, 2026  
**Prepared By:** Akshayakumar M  
**Registration No.:** 722825106013  
**Course:** U23CS382 - Python Programming  
**Academic Year:** 2025-2026  

---

## TABLE OF CONTENTS

1. [Introduction](#1-introduction)
2. [Overall Description](#2-overall-description)
3. [Functional Requirements](#3-functional-requirements)
4. [External Interface Requirements](#4-external-interface-requirements)
5. [Non-Functional Requirements](#5-non-functional-requirements)
6. [System Architecture & Design](#6-system-architecture--design)
7. [Data Requirements](#7-data-requirements)
8. [Definitions, Acronyms & Abbreviations](#8-definitions-acronyms--abbreviations)

---

## 1. INTRODUCTION

### 1.1 Purpose

The Health Chain application is a comprehensive Digital Vaccination & Immunization Tracker system designed to efficiently manage and analyze vaccination records. It serves as a centralized platform for tracking beneficiaries' immunization status, managing vaccination history, and generating analytical reports for public health monitoring.

### 1.2 Scope

The Health Chain system encompasses:

- **Beneficiary Management:** Complete CRUD operations on vaccination records
- **Vaccination Tracking:** Monitor vaccine types, doses, dates, and schedule
- **Data Analysis:** Generate statistics, trends, and visualizations
- **Reporting:** Generate certificates and detailed summary reports
- **Records Management:** Store, retrieve, update, and delete vaccination data
- **Certificate Generation:** Create official vaccination certificates

**Out of Scope:**
- Real-time SMS/Email notifications (phase 2)
- Mobile/Web application (future enhancement)
- Integration with government systems
- Biometric identification

### 1.3 Target Audience

- **Primary:** Public health officials, vaccination coordinators
- **Secondary:** Healthcare workers, administrators
- **Academic:** Educational institution for Python programming demonstration

### 1.4 How to Use This Document

This document provides comprehensive specifications for developers, testers, and stakeholders. Technical sections describe implementation constraints, while functional sections outline system capabilities.

---

## 2. OVERALL DESCRIPTION

### 2.1 Product Perspective

Health Chain is an independent, desktop-based application that manages vaccination records locally or through MongoDB. It operates as a standalone system with the following components:

- **Frontend:** CLI-based menu-driven interface
- **Backend:** Database abstraction layer supporting both JSON and MongoDB
- **Business Logic:** CRUD operations, validation, analytics
- **Output:** Reports, certificates, and visualizations

### 2.2 Product Features

#### Major Features:
1. **Complete CRUD Operations** - Create, Read, Update, Delete vaccination records
2. **Search Functionality** - Search by Beneficiary ID or Name
3. **Certificate Generation** - Generate official vaccination certificates
4. **Summary Reports** - Comprehensive immunization statistics
5. **Data Analytics** - Visual dashboard with trends and distributions
6. **Upcoming Alerts** - Track vaccinations due within 30 days
7. **Age Group Analysis** - Categorize beneficiaries by age groups
8. **Multiple Database Support** - JSON or MongoDB backend

#### Secondary Features:
- Input validation for all fields
- User-friendly error messages
- Sample data loader
- Professional report formatting
- Matplotlib-based visualizations

### 2.3 User Classes & Characteristics

#### User Class 1: Health Administrator
- **Characteristics:** Technical/semi-technical
- **Responsibilities:** Manage records, generate reports, monitor trends
- **Frequency:** Daily usage

#### User Class 2: Field Health Worker
- **Characteristics:** Basic computer literacy
- **Responsibilities:** Add/search records, print certificates
- **Frequency:** Regular usage during campaigns

#### User Class 3: Academic/Tester
- **Characteristics:** Full technical understanding
- **Responsibilities:** Development, testing, enhancement
- **Frequency:** Development phase

### 2.4 Operating Environment

- **Platform:** Windows, Linux, macOS
- **Python Version:** Python 3.7 or higher
- **Database Options:**
  - **JSON:** SQLite-based file storage (no additional setup)
  - **MongoDB:** Community Edition 4.0+ (optional)
- **Memory:** Minimum 256 MB RAM
- **Storage:** 100 MB free space for application + data
- **Dependencies:** Pandas, Matplotlib, PyMongo (optional)

### 2.5 Design & Implementation Constraints

1. **Language:** Pure Python 3.x
2. **Database:** Must support abstraction (JSON or MongoDB)
3. **Libraries:** Use standard and common open-source libraries only
4. **Code Structure:** Object-Oriented Programming principles
5. **File Handling:** Text format for certificates and reports
6. **Visualization:** PNG format for charts (matplotlib)

### 2.6 Assumptions & Dependencies

**Assumptions:**
- Users have basic computer literacy
- System clock is correctly set
- Sufficient disk space available
- Python 3.7+ is installed

**Dependencies:**
- pandas >= 2.0.0 (data analysis)
- matplotlib >= 3.7.0 (visualization)
- pymongo >= 4.0.0 (optional, for MongoDB)
- Python standard library (json, datetime, pathlib, etc.)

---

## 3. FUNCTIONAL REQUIREMENTS

### 3.1 CRUD Operations

#### 3.1.1 Create - Add Vaccination Record

**Requirement:** FR-001  
**Description:** System shall allow users to add new vaccination records with complete beneficiary details.

**Inputs:**
- Beneficiary ID (required, string, 3+ characters, unique)
- Name (required, string, 2+ characters)
- Age (required, integer, 1-150 years)
- Vaccine Type (required, from predefined list)
- Dose Number (required, integer, ≥1)
- Vaccination Date (required, YYYY-MM-DD format)
- Next Due Date (required, YYYY-MM-DD format)

**Processing:**
1. Validate all inputs
2. Check for duplicate Beneficiary ID
3. Create VaccinationRecord object
4. Insert into database
5. Provide confirmation message

**Output:** Success/error message with record details

**Acceptance Criteria:**
- Record added within 1 second
- Validation prevents invalid entries
- Duplicate IDs are rejected
- Data persists after application restart

---

#### 3.1.2 Read - View Records

**Requirement:** FR-002  
**Description:** System shall display all vaccination records in a formatted table.

**Inputs:** None (automatic retrieval from database)

**Processing:**
1. Query all records from database
2. Format data in tabular form
3. Display with appropriate headers

**Output:** Formatted table with columns: ID, Name, Age, Vaccine, Dose, Date, Next Due

**Acceptance Criteria:**
- Display up to 1000 records without performance issues
- Table is properly formatted and readable
- Total record count is displayed

---

#### 3.1.3 Read - Search Records

**Requirement:** FR-003  
**Description:** System shall support searching records by ID or Name.

**Inputs:**
- Beneficiary ID (FR-003a) OR
- Name (partial match supported) (FR-003b)

**Processing:**
1. Validate input
2. Query database with filter
3. Display matching records with all details

**Output:** Record details or "No records found" message

**Acceptance Criteria:**
- Case-insensitive name search
- Partial name matching works
- Single record ID search is exact
- Search results include all relevant fields

---

#### 3.1.4 Update - Modify Records

**Requirement:** FR-004  
**Description:** System shall allow updating specific fields of existing records.

**Inputs:**
- Beneficiary ID (required for identification)
- Optional fields:
  - New Dose Number
  - New Vaccination Date
  - New Next Due Date
  - New Vaccine Type

**Processing:**
1. Locate record by ID
2. Display current values
3. Accept optional updates
4. Validate new values
5. Update only changed fields
6. Persist changes

**Output:** Success message with updated record

**Acceptance Criteria:**
- Only changed fields are updated
- Dates are validated
- Record is fully updated within 1 second
- Changes persist after restart

---

#### 3.1.5 Delete - Remove Records

**Requirement:** FR-005  
**Description:** System shall allow deletion of vaccination records with confirmation.

**Inputs:**
- Beneficiary ID (required)
- Confirmation (yes/no)

**Processing:**
1. Locate record by ID
2. Display record details
3. Request confirmation
4. Delete if confirmed
5. Provide confirmation

**Output:** Success/cancellation message

**Acceptance Criteria:**
- Confirmation is mandatory
- Deletion is immediate
- Deleted data cannot be recovered (unless backup exists)
- Successful deletion message is clear

---

### 3.2 File Handling Requirements

#### 3.2.1 Certificate Generation

**Requirement:** FR-006  
**Description:** System shall generate professional vaccination certificates as text files.

**Inputs:** Beneficiary ID

**Processing:**
1. Retrieve record from database
2. Generate unique certificate number
3. Format certificate content
4. Save to reports/ directory
5. Provide filename confirmation

**Output:** Text file with certificate format including:
- Certificate number
- Issue date
- Beneficiary details
- Vaccination details
- Official statement

**Acceptance Criteria:**
- Certificate saves as `certificate_{ID}.txt`
- Contains all required information
- Professionally formatted
- Unicode characters supported

---

#### 3.2.2 Summary Report Generation

**Requirement:** FR-007  
**Description:** System shall generate comprehensive immunization summary reports.

**Report Sections:**
1. Header with generation date/time
2. Total record count
3. Vaccine-wise distribution with percentages
4. Age group distribution
5. Monthly vaccination trend
6. Age statistics (min, max, average)
7. Dose-wise distribution
8. Detailed individual records list

**Processing:**
1. Query all records
2. Calculate statistics
3. Generate formatted report
4. Save to reports/ directory

**Output:** Text file named `summary_{YYYY-MM-DD}.txt`

**Acceptance Criteria:**
- Generates within 2 seconds for 500+ records
- All statistics are accurate
- File is properly formatted and readable
- Contains actionable insights

---

### 3.3 Analytical Features

#### 3.3.1 Data Analytics Dashboard

**Requirement:** FR-008  
**Description:** System shall analyze vaccination data and generate visualizations.

**Analytics Provided:**
1. **Vaccine Distribution** - Bar chart showing vaccine-wise doses
2. **Monthly Trends** - Line chart showing vaccinations per month
3. **Age Group Analysis** - Pie chart showing age distribution
4. **Dose Distribution** - Bar chart of dose frequencies
5. **Age Histogram** - Distribution of ages
6. **Statistical Summary Table** - Key metrics

**Data Points Calculated:**
- Total vaccinations
- Unique beneficiaries
- Average age, age range
- Vaccine count
- Average dose number
- Date range of records

**Processing:**
1. Load all records into Pandas DataFrame
2. Calculate statistics
3. Generate multiple matplotlib charts
4. Combine into dashboard
5. Save as PNG image

**Output:** `vaccination_analytics_dashboard.png` in charts/ directory

**Acceptance Criteria:**
- Dashboard displays within 3 seconds
- All visualizations are clear and properly labeled
- Statistics are accurate
- Chart colors are professional
- No rendering errors

---

#### 3.3.2 Upcoming Due Vaccinations

**Requirement:** FR-009  
**Description:** System shall identify and display vaccinations due in next 30 days.

**Processing:**
1. Get current date
2. Calculate 30-day window
3. Filter records with next_due_date in window
4. Sort by urgency (days remaining)
5. Provide status indicators

**Status System:**
- 🔴 URGENT: ≤7 days
- 🟡 SOON: 8-14 days
- 🟢 UPCOMING: 15-30 days

**Output:** Formatted table with urgency indicators

**Acceptance Criteria:**
- Calculations are accurate
- Sorting by days left is correct
- Status indicators are clear
- Counts by urgency level are shown

---

### 3.4 Data Validation Requirements

#### 3.4.1 Input Validation

**Requirement:** FR-010  
**Description:** All user inputs shall be validated before acceptance.

**Validation Rules:**

| Field | Validation Rules |
|-------|-----------------|
| Beneficiary ID | Non-empty, 3+ chars, unique, alphanumeric |
| Name | Non-empty, 2+ chars, alphabetic + spaces |
| Age | Integer, 1-150, no decimals |
| Vaccine Type | Must be from predefined list |
| Dose Number | Positive integer, ≥1 |
| Vaccination Date | Valid date, YYYY-MM-DD format |
| Next Due Date | Valid date, YYYY-MM-DD format |

**Error Handling:**
- Display clear error messages
- Suggest correct format
- Allow re-entry without losing form state
- Never crash on invalid input

**Acceptance Criteria:**
- Invalid inputs are rejected
- Error messages are helpful
- Users can correct and retry
- Application never crashes

---

#### 3.4.2 Database Error Handling

**Requirement:** FR-011  
**Description:** System shall handle database errors gracefully.

**Expected Scenarios:**
- Database file corruption
- Disk full errors
- Permission denied
- MongoDB connection failure
- Network timeout

**Response:**
- Log error details
- Display user-friendly message
- Attempt fallback (JSON if MongoDB fails)
- Suggest corrective action

---

### 3.5 Sample Data

**Requirement:** FR-012  
**Description:** System shall include a sample data loader for testing and demonstration.

**Sample Data Features:**
- 20 diverse sample records
- Covers all vaccine types
- Various age groups (infant to elderly)
- Multiple months of data
- Mix of due and completed vaccinations

**Processing:**
- Check if records already exist (don't duplicate)
- Load records one by one
- Report count of new vs existing records

---

## 4. EXTERNAL INTERFACE REQUIREMENTS

### 4.1 User Interface

#### 4.1.1 CLI Menu Interface

**Menu Structure:**
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃              HEALTH CHAIN - MAIN MENU                ┃
┠────────────────────────────────────────────────────────┨
┃ 1.  Add New Vaccination Record                        ┃
┃ 2.  View All Records                                  ┃
┃ 3.  Search Record by ID                               ┃
┃ 4.  Search Records by Name                            ┃
┃ 5.  Update Record                                     ┃
┃ 6.  Delete Record                                     ┃
┃ 7.  Generate Vaccination Certificate                  ┃
┃ 8.  Generate Summary Report                           ┃
┃ 9.  Analytics & Visualization                         ┃
┃ 10. Upcoming Due Vaccinations                         ┃
┃ 11. Load Sample Data                                  ┃
┃ Q.  Quit                                              ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

**Input/Output Standards:**
- Clear prompts for user input
- Confirmed messages for successful operations
- Error messages prefixed with [✗]
- Success messages prefixed with [✓]
- Formatted tables for data display

#### 4.1.2 Report Format

**Certificate Format:**
- Professional header with box drawing characters
- Certificate number, issue date
- Beneficiary and vaccination details
- Official statement
- Footer with system identification

**Summary Report Format:**
- Report header with generation timestamp
- Statistical sections with separators
- Tables with aligned columns
- Percentage calculations for distributions
- Actionable insights

### 4.2 Hardware Interfaces

**Input Devices:**
- Keyboard for user input
- Mouse (optional, for terminal selection)

**Output Devices:**
- Display/Monitor (1024x768 minimum for charts)
- File system for report storage
- Console for text output

### 4.3 Software Interfaces

#### 4.3.1 Database Interface

**JSON Database:**
- File path: `health_chain_db.json`
- Automatic creation if not exists
- Read/write on each operation
- Thread-safe (sequential access)

**MongoDB Interface:**
- Connection string: `mongodb://localhost:27017/`
- Database: `health_chain`
- Collection: `vaccinations`
- Automatic index creation on connection
- Connection pooling for performance

#### 4.3.2 External Libraries

```python
pandas          # Data manipulation and analysis
matplotlib      # Chart and visualization generation
pymongo         # MongoDB client (optional)
```

### 4.4 Communication Interfaces

**Data Exchange Formats:**
- JSON for database storage
- Text (UTF-8) for certificates and reports
- PNG for visualizations
- CSV exportable (future enhancement)

---

## 5. NON-FUNCTIONAL REQUIREMENTS

### 5.1 Performance Requirements

| Metric | Requirement |
|--------|------------|
| Record Addition | < 1 second |
| Record Search | < 500 ms |
| Record Display (500 records) | < 2 seconds |
| Report Generation | < 5 seconds |
| Analytics Calculation | < 3 seconds |
| Certificate Generation | < 1 second |

### 5.2 Security Requirements

#### 5.2.1 Data Security
- **Requirement:** NFR-001  
- Store data locally or in MongoDB without encryption (phase 2)
- No sensitive data like passwords stored
- File permissions: Read/Write for application user only
- Backup before major operations (manual)

#### 5.2.2 Access Control
- **Requirement:** NFR-002  
- Single-user application (no multi-user authentication)
- Future: Add user authentication and role-based access

#### 5.2.3 Input Security
- **Requirement:** NFR-003  
- All user inputs sanitized
- SQL injection protection (no SQL used in JSON DB)
- Path traversal prevention in file operations

### 5.3 Reliability Requirements

#### 5.3.1 Availability
- **Requirement:** NFR-004  
- Application uptime: 99% (during usage hours)
- Graceful error recovery
- Automatic fallback from MongoDB to JSON

#### 5.3.2 Data Integrity
- **Requirement:** NFR-005  
- No data loss during network interruption
- Unique index on Beneficiary ID ensures no duplicates
- All changes persist to storage immediately
- Validation ensures data consistency

#### 5.3.3 Recoverability
- **Requirement:** NFR-006  
- Application restart recovers state from database
- Database file corruption detection
- Manual backup/restore capability (future)

### 5.4 Usability Requirements

#### 5.4.1 User Interface
- **Requirement:** NFR-007  
- Menu-driven interface, no command-line arguments required
- Clear navigation between screens
- Consistent formatting throughout
- Help messages for each field
- Input validation with correction prompts

#### 5.4.2 Error Handling
- **Requirement:** NFR-008  
- User-friendly error messages (avoid stack traces)
- Suggest corrective actions
- Never crash on invalid input
- Clear distinction between errors and warnings

#### 5.4.3 Accessibility
- **Requirement:** NFR-009  
- Unicode support for international names
- Standard terminal colors (compatible with all terminals)
- 80+ column width support minimum
- Clear visual hierarchy with formatting

### 5.5 Maintainability Requirements

#### 5.5.1 Code Structure
- **Requirement:** NFR-010  
- Modular OOP design with clear separation of concerns
- Abstraction layer for database operations
- Comprehensive code comments and docstrings
- Consistent naming conventions

#### 5.5.2 Documentation
- **Requirement:** NFR-011  
- Inline code documentation
- Function docstrings (purpose, params, returns)
- Class documentation (responsibilities, usage)
- README with setup instructions

#### 5.5.3 Testing
- **Requirement:** NFR-012  
- Manual test cases for all CRUD operations
- Edge case testing (boundary values)
- Error scenario testing
- Full system integration testing

### 5.6 Scalability Requirements

#### 5.6.1 Data Scalability
- **Requirement:** NFR-013  
- Support 10,000+ records without performance degradation
- Efficient database indexing
- Lazy loading for large datasets (future)

#### 5.6.2 Functional Scalability
- **Requirement:** NFR-014  
- Easy to add new vaccine types
- Simple to extend with new features
- Microservices-ready architecture (future)

### 5.7 Portability Requirements

- **Requirement:** NFR-015  
- Pure Python implementation (no compiled components)
- Compatible with Windows, Linux, macOS
- Single executable deployment option (future)
- Works offline (JSON mode)

### 5.8 Supportability Requirements

- **Requirement:** NFR-016  
- Setup guide for MongoDB connection
- Troubleshooting documentation
- Sample data for testing
- Error codes and solutions

---

## 6. SYSTEM ARCHITECTURE & DESIGN

### 6.1 Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                  PRESENTATION LAYER                     │
│            (CLI Menu Interface / User I/O)             │
└─────────────────────────────────────────────────────────┘
                            │
┌─────────────────────────────────────────────────────────┐
│                 BUSINESS LOGIC LAYER                    │
│   HealthChain Class (CRUD, Analytics, Reports)         │
│   InputValidator (Data Validation)                      │
│   VaccinationRecord (Data Model)                        │
└─────────────────────────────────────────────────────────┘
                            │
┌─────────────────────────────────────────────────────────┐
│               DATABASE ABSTRACTION LAYER                │
│   ┌──────────────────┬─────────────────────┐           │
│   │ DatabaseInterface│ (Abstract Base)     │           │
│   └──────┬───────────┴──────────┬──────────┘            │
│          │                      │                       │
│    ┌─────▼──────────┐    ┌──────▼──────────┐           │
│    │ JSONDatabase   │    │ MongoDBConnection           │
│    │ (Local JSON)   │    │ (MongoDB Remote)            │
│    └────────────────┘    └─────────────────┘           │
└─────────────────────────────────────────────────────────┘
                            │
┌─────────────────────────────────────────────────────────┐
│                  STORAGE LAYER                          │
│   ┌──────────────────┬──────────────────┐              │
│   │  JSON Database   │  MongoDB Database │              │
│   │ (Local File)     │  (Remote Server)  │              │
│   └──────────────────┴──────────────────┘              │
│   ┌──────────────────┬──────────────────┐              │
│   │  Reports Dir     │   Charts Dir      │              │
│   │ (Certificates)   │  (Visualizations) │              │
│   └──────────────────┴──────────────────┘              │
└─────────────────────────────────────────────────────────┘
```

### 6.2 Class Design

#### HealthChain (Main Class)
```
HealthChain
├── __init__() - Initialize application
├── CRUD Operations
│   ├── add_record() - Create new vaccination record
│   ├── view_all_records() - Read and display records
│   ├── search_record_by_id() - Search by ID
│   ├── search_record_by_name() - Search by name
│   ├── update_record() - Update existing record
│   └── delete_record() - Delete record
├── File Handling
│   ├── generate_certificate() - Create certificate file
│   └── generate_summary_report() - Create report file
├── Analytics
│   ├── show_analytics() - Display analysis and charts
│   └── _generate_charts() - Create visualizations
└── Utilities
    ├── check_due_vaccinations() - Show upcoming dates
    └── load_sample_data() - Load test data
```

#### VaccinationRecord (Data Model)
```
VaccinationRecord
├── Properties (Private)
│   ├── __beneficiary_id
│   ├── __name
│   ├── __age
│   ├── __vaccine_type
│   ├── __dose_number
│   ├── __vaccination_date
│   └── __next_due_date
├── Properties (Public - Read-only)
│   ├── beneficiary_id @property
│   ├── name @property
│   ├── age @property
│   ├── vaccine_type @property
│   ├── dose_number @property
│   ├── vaccination_date @property
│   └── next_due_date @property
├── Validation
│   └── _validate_inputs() - Comprehensive validation
├── Utilities
│   ├── to_dict() - Convert to dictionary
│   ├── get_age_group() - Classify age
│   └── __str__() - String representation
```

#### Database Layer
```
DatabaseInterface (Abstract)
├── insert_one()
├── find()
├── find_one()
├── update_one()
├── delete_one()
└── count_documents()

JSONDatabase (Concrete Implementation)
├── _load() - Load from JSON file
├── _save() - Save to JSON file
└── [implements all abstract methods]

MongoDBConnection (Concrete Implementation)
├── MongoDB connection setup
├── Index creation
└── [implements all abstract methods]
```

### 6.3 Data Flow

#### Add Record Flow
```
User Input → InputValidator → VaccinationRecord.validate()
    → VaccinationRecord.to_dict()
    → database.insert_one()
    → Success Message
```

#### Search Record Flow
```
User Input → database.find(query)
    → Format Results
    → Display Table
```

#### Generate Report Flow
```
database.find() → Process Records
    → Calculate Statistics
    → Format Text
    → Write to File
    → Confirmation
```

#### Analytics Flow
```
database.find() → Pandas DataFrame
    → Calculate Statistics
    → Generate Charts with Matplotlib
    → Save PNG
```

### 6.4 Database Schema

#### Vaccination Record Collection

```json
{
  "beneficiary_id": "HC001",
  "name": "Arjun Kumar",
  "age": 28,
  "vaccine_type": "COVID-19",
  "dose_number": 1,
  "vaccination_date": "2026-01-05",
  "next_due_date": "2026-02-05"
}
```

**Indexes:**
- Primary: `beneficiary_id` (Unique)
- Secondary: `name` (for search)
- Secondary: `vaccination_date` (for trend analysis)
- Secondary: `vaccine_type` (for distribution)

### 6.5 Module Responsibilities

| Module | Responsibility |
|--------|-----------------|
| health_chain_mongodb.py | Main application, all classes |
| Database Layer | Abstract DB operations |
| Model Layer | VaccinationRecord entity |
| Validation Layer | Input validation rules |
| UI Layer | Menu, prompts, formatting |
| Analytics | Data processing, visualization |
| File I/O | Certificate, report generation |

---

## 7. DATA REQUIREMENTS

### 7.1 Data Structure

**Vaccination Record:**
- Beneficiary ID: String (3-20 chars, unique)
- Name: String (2-100 chars)
- Age: Integer (1-150)
- Vaccine Type: String (enumerated)
- Dose Number: Integer (1-10)
- Vaccination Date: Date (YYYY-MM-DD)
- Next Due Date: Date (YYYY-MM-DD)

### 7.2 Supported Vaccine Types

Standard WHO-approved vaccines:
- COVID-19
- Polio
- Hepatitis-B
- MMR (Measles, Mumps, Rubella)
- DPT (Diphtheria, Pertussis, Tetanus)
- BCG (Bacillus Calmette-Guérin)
- Hepatitis-A
- Typhoid
- Varicella
- Japanese Encephalitis

### 7.3 Data Storage

**JSON Storage:**
- File: `health_chain_db.json`
- Format: JSON array of objects
- Encoding: UTF-8
- Auto-created on first use

**MongoDB Storage:**
- Database: `health_chain`
- Collection: `vaccinations`
- Authentication: Optional (configured at runtime)

### 7.4 Data Retention

- All historical records retained indefinitely
- No automatic archival (manual deletion required)
- Backup recommended before major operations

---

## 8. DEFINITIONS, ACRONYMS & ABBREVIATIONS

### Definitions

| Term | Definition |
|------|-----------|
| Beneficiary | Individual receiving vaccination |
| Immunization | Process of making immune to disease |
| Dose | Single administration of vaccine |
| Due Date | Recommended date for next vaccination |
| Certificate | Official proof of vaccination |
| Dashboard | Summary view of analytics |

### Acronyms

| Acronym | Meaning |
|---------|---------|
| CRUD | Create, Read, Update, Delete |
| CLI | Command Line Interface |
| JSON | JavaScript Object Notation |
| DB | Database |
| SQL | Structured Query Language |
| OOP | Object-Oriented Programming |
| WHO | World Health Organization |
| NFR | Non-Functional Requirement |
| FR | Functional Requirement |
| CSV | Comma-Separated Values |
| PNG | Portable Network Graphics |
| UTF-8 | Unicode Transformation Format (8-bit) |

### Data Types

| Type | Specification |
|------|---------------|
| String | UTF-8 encoded text |
| Integer | 32-bit signed integer |
| Date | YYYY-MM-DD format |
| Boolean | True/False |
| Array | List of objects |
| Object | Key-value pairs |

---

## APPENDIX A: SAMPLE DATABASE RECORDS

```json
{
  "records": [
    {
      "beneficiary_id": "HC001",
      "name": "Arjun Kumar",
      "age": 28,
      "vaccine_type": "COVID-19",
      "dose_number": 1,
      "vaccination_date": "2026-01-05",
      "next_due_date": "2026-02-05"
    },
    {
      "beneficiary_id": "HC002",
      "name": "Priya Sharma",
      "age": 32,
      "vaccine_type": "COVID-19",
      "dose_number": 2,
      "vaccination_date": "2026-01-20",
      "next_due_date": "2026-07-20"
    },
    {
      "beneficiary_id": "HC013",
      "name": "Baby Priya",
      "age": 1,
      "vaccine_type": "BCG",
      "dose_number": 1,
      "vaccination_date": "2026-01-10",
      "next_due_date": "2027-01-10"
    }
  ]
}
```

---

## APPENDIX B: API REFERENCE

### Database Interface Methods

```python
# Insert a record
database.insert_one(document: Dict) -> Dict

# Retrieve records
database.find(query: Optional[Dict] = None) -> List[Dict]
database.find_one(query: Dict) -> Optional[Dict]

# Update a record
database.update_one(query: Dict, update: Dict) -> bool

# Delete a record
database.delete_one(query: Dict) -> bool

# Count records
database.count_documents(query: Optional[Dict] = None) -> int
```

### Query Examples

```python
# Find by ID
database.find_one({"beneficiary_id": "HC001"})

# Find by vaccine type
database.find({"vaccine_type": "COVID-19"})

# Count total records
database.count_documents()

# Update dose number
database.update_one({"beneficiary_id": "HC001"}, {"$set": {"dose_number": 2}})

# Delete record
database.delete_one({"beneficiary_id": "HC001"})
```

---

**Document Approval**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Developer | Akshayakumar M | ___________ | ___/___/____ |
| Reviewer | Course Instructor | ___________ | ___/___/____ |

---

**End of Document**

*This SRS document is comprehensive and serves as reference for development, testing, and maintenance of the Health Chain application.*
