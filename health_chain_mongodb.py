# -*- coding: utf-8 -*-
"""
============================================================
  HEALTH CHAIN - Digital Vaccination & Immunization Tracker
  Enhanced Version with MongoDB Integration

  Student  : Akshayakumar M  |  Reg No : 722825106013
  Course   : U23CS382 - Python Programming  |  I ECE A
  Academic Year: 2025-2026

  Features:
  - Full CRUD operations on vaccination records
  - MongoDB backend with PyMongo (or JSON fallback)
  - Advanced analytics and visualizations
  - Certificate and report generation
  - Age group analysis and trends
  - Input validation and error handling
============================================================
"""

import json
import os
import sys
import datetime
import re
from pathlib import Path

# Force stdout to UTF-8 to support Unicode box drawing in Windows console
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
from typing import Dict, List, Optional, Tuple
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Optional MongoDB support
try:
    from pymongo import MongoClient
    MONGODB_AVAILABLE = True
except ImportError:
    MONGODB_AVAILABLE = False
    print("[Warning] PyMongo not installed. Using JSON database fallback.")


# ─────────────────────────────────────────────────────────────
#  DATABASE LAYER - Abstract Interface
# ─────────────────────────────────────────────────────────────

class DatabaseInterface:
    """Abstract base class for database operations."""
    
    def insert_one(self, document: Dict) -> Dict:
        raise NotImplementedError
    
    def find(self, query: Optional[Dict] = None) -> List[Dict]:
        raise NotImplementedError
    
    def find_one(self, query: Dict) -> Optional[Dict]:
        raise NotImplementedError
    
    def update_one(self, query: Dict, update: Dict) -> bool:
        raise NotImplementedError
    
    def delete_one(self, query: Dict) -> bool:
        raise NotImplementedError
    
    def count_documents(self, query: Optional[Dict] = None) -> int:
        raise NotImplementedError


# ─────────────────────────────────────────────────────────────
#  MongoDB Implementation (Production)
# ─────────────────────────────────────────────────────────────

class MongoDBConnection(DatabaseInterface):
    """Real MongoDB connection using PyMongo."""
    
    def __init__(self, connection_string: str = "mongodb://localhost:27017/",
                 db_name: str = "health_chain",
                 collection_name: str = "vaccinations"):
        """
        Initialize MongoDB connection.
        
        Args:
            connection_string: MongoDB URI
            db_name: Database name
            collection_name: Collection name
        """
        try:
            self.client = MongoClient(connection_string, serverSelectionTimeoutMS=5000)
            self.client.admin.command('ping')  # Test connection
            self.db = self.client[db_name]
            self.collection = self.db[collection_name]
            print(f"[OK] Connected to MongoDB: {db_name}/{collection_name}")
            
            # Create indexes for better performance
            self.collection.create_index("beneficiary_id", unique=True)
            self.collection.create_index("name")
            self.collection.create_index("vaccination_date")
            
        except Exception as e:
            print(f"[✗] MongoDB connection failed: {e}")
            print("    Falling back to JSON database...")
            raise
    
    def insert_one(self, document: Dict) -> Dict:
        """Insert a single document."""
        result = self.collection.insert_one(document)
        document['_id'] = str(result.inserted_id)
        return document
    
    def find(self, query: Optional[Dict] = None) -> List[Dict]:
        """Find documents matching query."""
        if query is None:
            query = {}
        return list(self.collection.find(query))
    
    def find_one(self, query: Dict) -> Optional[Dict]:
        """Find first document matching query."""
        return self.collection.find_one(query)
    
    def update_one(self, query: Dict, update: Dict) -> bool:
        """Update first matching document."""
        result = self.collection.update_one(query, update)
        return result.modified_count > 0
    
    def delete_one(self, query: Dict) -> bool:
        """Delete first matching document."""
        result = self.collection.delete_one(query)
        return result.deleted_count > 0
    
    def count_documents(self, query: Optional[Dict] = None) -> int:
        """Count documents matching query."""
        if query is None:
            query = {}
        return self.collection.count_documents(query)


# ─────────────────────────────────────────────────────────────
#  JSON Database Implementation (Fallback/Development)
# ─────────────────────────────────────────────────────────────

class JSONDatabase(DatabaseInterface):
    """Local JSON file database for development/testing."""
    
    def __init__(self, db_file: str = "health_chain_db.json"):
        """Initialize JSON database."""
        self.db_file = db_file
        self._load()
        print(f"[OK] Using JSON database: {db_file}")
    
    def _load(self) -> None:
        """Load data from JSON file."""
        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, "r", encoding="utf-8") as f:
                    self._data = json.load(f)
            except (json.JSONDecodeError, IOError):
                self._data = []
        else:
            self._data = []
    
    def _save(self) -> None:
        """Save data to JSON file."""
        try:
            with open(self.db_file, "w", encoding="utf-8") as f:
                json.dump(self._data, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"[Error] Failed to save database: {e}")
    
    def insert_one(self, document: Dict) -> Dict:
        """Insert a single document."""
        self._data.append(document)
        self._save()
        return document
    
    def find(self, query: Optional[Dict] = None) -> List[Dict]:
        """Find documents matching query."""
        if not query:
            return list(self._data)
        
        result = []
        for doc in self._data:
            if all(doc.get(k) == v for k, v in query.items()):
                result.append(doc)
        return result
    
    def find_one(self, query: Dict) -> Optional[Dict]:
        """Find first document matching query."""
        results = self.find(query)
        return results[0] if results else None
    
    def update_one(self, query: Dict, update: Dict) -> bool:
        """Update first matching document."""
        for doc in self._data:
            if all(doc.get(k) == v for k, v in query.items()):
                doc.update(update.get("$set", {}))
                self._save()
                return True
        return False
    
    def delete_one(self, query: Dict) -> bool:
        """Delete first matching document."""
        for i, doc in enumerate(self._data):
            if all(doc.get(k) == v for k, v in query.items()):
                self._data.pop(i)
                self._save()
                return True
        return False
    
    def count_documents(self, query: Optional[Dict] = None) -> int:
        """Count documents matching query."""
        return len(self.find(query))


# ─────────────────────────────────────────────────────────────
#  OOP: VaccinationRecord Class (Data Model)
# ─────────────────────────────────────────────────────────────

class VaccinationRecord:
    """
    Encapsulates a single vaccination record.
    Demonstrates OOP principles: Encapsulation, Data Validation.
    """
    
    # Allowed vaccine types
    VACCINE_TYPES = [
        "COVID-19", "Polio", "Hepatitis-B", "MMR",
        "DPT", "BCG", "Hepatitis-A", "Typhoid",
        "Varicella", "Japanese Encephalitis"
    ]
    
    def __init__(self, beneficiary_id: str, name: str, age: int,
                 vaccine_type: str, dose_number: int,
                 vaccination_date: str, next_due_date: str):
        """Initialize vaccination record with validation."""
        self._validate_inputs(beneficiary_id, name, age, vaccine_type,
                             dose_number, vaccination_date, next_due_date)
        
        self.__beneficiary_id = beneficiary_id
        self.__name = name
        self.__age = age
        self.__vaccine_type = vaccine_type
        self.__dose_number = dose_number
        self.__vaccination_date = vaccination_date
        self.__next_due_date = next_due_date
    
    @staticmethod
    def _validate_inputs(bid: str, name: str, age: int, vtype: str,
                        dose: int, vdate: str, ndate: str) -> None:
        """Validate all inputs."""
        if not bid or not isinstance(bid, str):
            raise ValueError("Beneficiary ID must be a non-empty string")
        
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")
        
        if not isinstance(age, int) or age <= 0 or age > 150:
            raise ValueError("Age must be between 1 and 150")
        
        if vtype not in VaccinationRecord.VACCINE_TYPES:
            raise ValueError(f"Invalid vaccine type. Allowed: {', '.join(VaccinationRecord.VACCINE_TYPES)}")
        
        if not isinstance(dose, int) or dose <= 0:
            raise ValueError("Dose number must be a positive integer")
        
        try:
            datetime.datetime.strptime(vdate, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Vaccination date must be in YYYY-MM-DD format")
        
        try:
            datetime.datetime.strptime(ndate, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Next due date must be in YYYY-MM-DD format")
    
    # Properties (Encapsulation)
    @property
    def beneficiary_id(self) -> str:
        return self.__beneficiary_id
    
    @property
    def name(self) -> str:
        return self.__name
    
    @property
    def age(self) -> int:
        return self.__age
    
    @property
    def vaccine_type(self) -> str:
        return self.__vaccine_type
    
    @property
    def dose_number(self) -> int:
        return self.__dose_number
    
    @property
    def vaccination_date(self) -> str:
        return self.__vaccination_date
    
    @property
    def next_due_date(self) -> str:
        return self.__next_due_date
    
    def get_age_group(self) -> str:
        """Classify age into groups for analysis."""
        if self.age < 1:
            return "Infant"
        elif self.age < 5:
            return "Toddler"
        elif self.age < 13:
            return "Child"
        elif self.age < 18:
            return "Adolescent"
        elif self.age < 65:
            return "Adult"
        else:
            return "Senior"
    
    def to_dict(self) -> Dict:
        """Convert record to dictionary."""
        return {
            "beneficiary_id": self.__beneficiary_id,
            "name": self.__name,
            "age": self.__age,
            "vaccine_type": self.__vaccine_type,
            "dose_number": self.__dose_number,
            "vaccination_date": self.__vaccination_date,
            "next_due_date": self.__next_due_date,
        }
    
    def __str__(self) -> str:
        """String representation."""
        return (f"[{self.__beneficiary_id}] {self.__name} | Age: {self.__age} | "
                f"Vaccine: {self.__vaccine_type} | Dose: {self.__dose_number} | "
                f"Date: {self.__vaccination_date}")
    
    def __repr__(self) -> str:
        """Developer-friendly representation."""
        return f"VaccinationRecord({self.__beneficiary_id}, {self.__name})"


# ─────────────────────────────────────────────────────────────
#  INPUT VALIDATION UTILITIES
# ─────────────────────────────────────────────────────────────

class InputValidator:
    """Utility class for input validation."""
    
    @staticmethod
    def get_beneficiary_id(prompt: str = "Beneficiary ID") -> str:
        """Generate a short, unique beneficiary ID."""
        import random
        import string
        
        while True:
            # Generate 8-character ID with uppercase letters and digits
            bid = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            
            # Check if ID already exists in database (if db is available)
            # For now, just return the generated ID
            return bid
    
    @staticmethod
    def get_name(prompt: str = "Name") -> str:
        """Get and validate name."""
        while True:
            name = input(f"  {prompt}: ").strip().title()
            if name and len(name) >= 2:
                return name
            print("  [!] Name must be at least 2 characters")
    
    @staticmethod
    def get_age(prompt: str = "Age") -> int:
        """Get and validate age."""
        while True:
            try:
                age = int(input(f"  {prompt}: ").strip())
                if 0 < age <= 150:
                    return age
                print("  [!] Age must be between 1 and 150")
            except ValueError:
                print("  [!] Age must be a number")
    
    @staticmethod
    def get_vaccine_type(prompt: str = "Vaccine Type") -> str:
        """Get and validate vaccine type."""
        print(f"  Available vaccines: {', '.join(VaccinationRecord.VACCINE_TYPES)}")
        while True:
            vtype = input(f"  {prompt}: ").strip()
            if vtype in VaccinationRecord.VACCINE_TYPES:
                return vtype
            print(f"  [!] Invalid vaccine. Choose from: {', '.join(VaccinationRecord.VACCINE_TYPES)}")
    
    @staticmethod
    def get_dose_number(prompt: str = "Dose Number") -> int:
        """Get and validate dose number."""
        while True:
            try:
                dose = int(input(f"  {prompt}: ").strip())
                if dose > 0:
                    return dose
                print("  [!] Dose number must be positive")
            except ValueError:
                print("  [!] Dose number must be a number")
    
    @staticmethod
    def get_date(prompt: str = "Date (YYYY-MM-DD)") -> str:
        """Get and validate date."""
        while True:
            date_str = input(f"  {prompt}: ").strip()
            try:
                datetime.datetime.strptime(date_str, "%Y-%m-%d")
                return date_str
            except ValueError:
                print("  [!] Date must be in YYYY-MM-DD format")


# ─────────────────────────────────────────────────────────────
#  MAIN APPLICATION CLASS
# ─────────────────────────────────────────────────────────────

class HealthChain:
    """
    Main application class for Health Chain.
    Implements all CRUD operations, analytics, and reporting.
    """
    
    def __init__(self, use_mongodb: bool = True):
        """
        Initialize HealthChain application.
        
        Args:
            use_mongodb: If True, try MongoDB; otherwise use JSON database
        """
        self.db = self._init_database(use_mongodb)
        Path("reports").mkdir(exist_ok=True)
        Path("charts").mkdir(exist_ok=True)
        print("[OK] Application initialized successfully\n")
    
    def _init_database(self, use_mongodb: bool) -> DatabaseInterface:
        """Initialize appropriate database backend."""
        if use_mongodb:
            if not MONGODB_AVAILABLE:
                print("[Warning] PyMongo not installed; using JSON database fallback.")
                return JSONDatabase()
            try:
                return MongoDBConnection()
            except Exception as e:
                print(f"[✗] MongoDB initialization failed: {e}")
                print("    Falling back to JSON database...")
                return JSONDatabase()
        return JSONDatabase()
    
    # ══════════════════════════════════════════════════════════
    #  C R E A T E - ADD NEW VACCINATION RECORD
    # ══════════════════════════════════════════════════════════
    
    def add_record(self) -> None:
        """Add a new vaccination record with validation."""
        print("\n" + "─" * 60)
        print("  ADD NEW VACCINATION RECORD")
        print("─" * 60)
        
        try:
            # Generate unique beneficiary ID
            bid = InputValidator.get_beneficiary_id()
            
            # Ensure uniqueness by checking database
            attempts = 0
            while self.db.find_one({"beneficiary_id": bid}) and attempts < 10:
                bid = InputValidator.get_beneficiary_id()
                attempts += 1
            
            if attempts >= 10:
                print("  [!] Could not generate unique ID. Please try again.")
                return
            
            name = InputValidator.get_name()
            age = InputValidator.get_age()
            vtype = InputValidator.get_vaccine_type()
            dose = InputValidator.get_dose_number()
            vdate = InputValidator.get_date("Vaccination Date (YYYY-MM-DD)")
            ndate = InputValidator.get_date("Next Due Date (YYYY-MM-DD)")
            
            # Create record object
            record = VaccinationRecord(bid, name, age, vtype, dose, vdate, ndate)
            self.db.insert_one(record.to_dict())
            
            print(f"\n  ✓ Record successfully added for {name}!")
            print(f"    Beneficiary ID: {bid}")
            
        except ValueError as e:
            print(f"  [✗] Validation Error: {e}")
        except Exception as e:
            print(f"  [✗] Database Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  R E A D - VIEW & SEARCH RECORDS
    # ══════════════════════════════════════════════════════════
    
    def view_all_records(self) -> None:
        """Display all vaccination records in a formatted table."""
        print("\n" + "─" * 100)
        print("  ALL VACCINATION RECORDS")
        print("─" * 100)
        
        records = self.db.find()
        
        if not records:
            print("  No records found in database.")
            return
        
        # Print header
        header = f"  {'ID':<12} {'Name':<18} {'Age':<5} {'Vaccine':<16} {'Dose':<6} {'Date':<12} {'Next Due':<12}"
        print(header)
        print("  " + "─" * 96)
        
        # Print records
        for r in records:
            print(f"  {r['beneficiary_id']:<12} {r['name']:<18} {r['age']:<5} "
                  f"{r['vaccine_type']:<16} {r['dose_number']:<6} "
                  f"{r['vaccination_date']:<12} {r['next_due_date']:<12}")
        
        print("  " + "─" * 96)
        print(f"  Total Records: {len(records)}")
    
    def search_record_by_id(self) -> None:
        """Search and display a record by Beneficiary ID."""
        print("\n" + "─" * 60)
        print("  SEARCH RECORD BY ID")
        print("─" * 60)
        
        try:
            bid = InputValidator.get_beneficiary_id("Enter Beneficiary ID")
            rec = self.db.find_one({"beneficiary_id": bid})
            
            if rec:
                print("\n  Record Found:")
                print("  " + "─" * 56)
                for key, value in rec.items():
                    if key != '_id':
                        display_key = key.replace('_', ' ').title()
                        print(f"  {display_key:<22}: {value}")
                print("  " + "─" * 56)
            else:
                print(f"  [!] No record found for ID: {bid}")
        except Exception as e:
            print(f"  [✗] Error: {e}")
    
    def search_record_by_name(self) -> None:
        """Search records by name."""
        print("\n" + "─" * 60)
        print("  SEARCH RECORDS BY NAME")
        print("─" * 60)
        
        try:
            search_name = input("  Enter name (partial match OK): ").strip().title()
            all_records = self.db.find()
            matching = [r for r in all_records if search_name.lower() in r['name'].lower()]
            
            if matching:
                print(f"\n  Found {len(matching)} record(s):")
                print("  " + "─" * 96)
                for r in matching:
                    print(f"  {r['beneficiary_id']:<12} {r['name']:<18} Age: {r['age']:<5} "
                          f"{r['vaccine_type']:<16} Dose: {r['dose_number']}")
                print("  " + "─" * 96)
            else:
                print(f"  [!] No records found for '{search_name}'")
        except Exception as e:
            print(f"  [✗] Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  U P D A T E - MODIFY EXISTING RECORD
    # ══════════════════════════════════════════════════════════
    
    def update_record(self) -> None:
        """Update existing vaccination record."""
        print("\n" + "─" * 60)
        print("  UPDATE VACCINATION RECORD")
        print("─" * 60)
        
        try:
            bid = InputValidator.get_beneficiary_id("Enter Beneficiary ID to update")
            rec = self.db.find_one({"beneficiary_id": bid})
            
            if not rec:
                print(f"  [!] No record found for ID: {bid}")
                return
            
            print(f"\n  Current Record: {rec['name']} | Age: {rec['age']} | "
                  f"{rec['vaccine_type']} Dose {rec['dose_number']}")
            print("  (Press Enter to keep current value)\n")
            
            updates = {}
            
            # Optional updates
            new_dose = input(f"  New Dose Number [{rec['dose_number']}]: ").strip()
            if new_dose:
                updates["dose_number"] = int(new_dose)
            
            new_vdate = input(f"  New Vaccination Date [{rec['vaccination_date']}]: ").strip()
            if new_vdate:
                datetime.datetime.strptime(new_vdate, "%Y-%m-%d")
                updates["vaccination_date"] = new_vdate
            
            new_ndate = input(f"  New Next Due Date [{rec['next_due_date']}]: ").strip()
            if new_ndate:
                datetime.datetime.strptime(new_ndate, "%Y-%m-%d")
                updates["next_due_date"] = new_ndate
            
            if updates:
                self.db.update_one({"beneficiary_id": bid}, {"$set": updates})
                print("\n  ✓ Record updated successfully!")
            else:
                print("\n  No changes made.")
        
        except ValueError as e:
            print(f"  [✗] Validation Error: {e}")
        except Exception as e:
            print(f"  [✗] Database Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  D E L E T E - REMOVE RECORD
    # ══════════════════════════════════════════════════════════
    
    def delete_record(self) -> None:
        """Delete a vaccination record."""
        print("\n" + "─" * 60)
        print("  DELETE VACCINATION RECORD")
        print("─" * 60)
        
        try:
            bid = InputValidator.get_beneficiary_id("Enter Beneficiary ID to delete")
            rec = self.db.find_one({"beneficiary_id": bid})
            
            if not rec:
                print(f"  [!] No record found for ID: {bid}")
                return
            
            print(f"\n  Record to delete:")
            print(f"    Name: {rec['name']}")
            print(f"    Age: {rec['age']}")
            print(f"    Vaccine: {rec['vaccine_type']} (Dose {rec['dose_number']})")
            
            confirm = input(f"\n  Confirm deletion? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                self.db.delete_one({"beneficiary_id": bid})
                print("  ✓ Record deleted successfully!")
            else:
                print("  Deletion cancelled.")
        
        except Exception as e:
            print(f"  [✗] Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  F I L E   H A N D L I N G - CERTIFICATE
    # ══════════════════════════════════════════════════════════
    
    def generate_certificate(self) -> None:
        """Generate and save vaccination certificate as text file."""
        print("\n" + "─" * 60)
        print("  GENERATE VACCINATION CERTIFICATE")
        print("─" * 60)
        
        try:
            bid = InputValidator.get_beneficiary_id()
            rec = self.db.find_one({"beneficiary_id": bid})
            
            if not rec:
                print(f"  [!] No record found for ID: {bid}")
                return
            
            filename = f"reports/certificate_{bid}.txt"
            created_date = datetime.date.today()
            cert_num = f"CERT-{bid}-{rec['dose_number']:02d}-{created_date.year}"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write("╔" + "═" * 58 + "╗\n")
                f.write("║" + " " * 10 + "HEALTH CHAIN VACCINATION CERTIFICATE" + " " * 12 + "║\n")
                f.write("╚" + "═" * 58 + "╝\n\n")
                
                f.write(f"  Certificate No    : {cert_num}\n")
                f.write(f"  Issued Date       : {created_date.strftime('%B %d, %Y')}\n\n")
                
                f.write("  ┌─ BENEFICIARY DETAILS ─────────────────────────────────┐\n")
                f.write(f"  │ Name              : {rec['name']:<50} │\n")
                f.write(f"  │ Beneficiary ID    : {rec['beneficiary_id']:<50} │\n")
                f.write(f"  │ Age               : {rec['age']} years{' ' * 44} │\n")
                f.write("  └────────────────────────────────────────────────────────┘\n\n")
                
                f.write("  ┌─ VACCINATION DETAILS ─────────────────────────────────┐\n")
                f.write(f"  │ Vaccine Type      : {rec['vaccine_type']:<50} │\n")
                f.write(f"  │ Dose Number       : {rec['dose_number']:<50} │\n")
                f.write(f"  │ Date Administered : {rec['vaccination_date']:<50} │\n")
                f.write(f"  │ Next Due Date     : {rec['next_due_date']:<50} │\n")
                f.write("  └────────────────────────────────────────────────────────┘\n\n")
                
                f.write("  STATEMENT:\n")
                f.write("  This certifies that the above-named beneficiary has successfully\n")
                f.write("  received the mentioned vaccine dose on the specified date.\n\n")
                f.write("  This certificate is valid for official use and serves as proof\n")
                f.write("  of immunization status.\n\n")
                
                f.write("╔" + "═" * 58 + "╗\n")
                f.write("║  Health Chain - Digital Immunization Tracker             ║\n")
                f.write("║  Academic Project | U23CS382 - Python Programming       ║\n")
                f.write("╚" + "═" * 58 + "╝\n")
            
            print(f"\n  ✓ Certificate generated successfully!")
            print(f"  File: {filename}")
            print(f"  Certificate No: {cert_num}")
        
        except Exception as e:
            print(f"  [✗] Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  F I L E   H A N D L I N G - SUMMARY REPORT
    # ══════════════════════════════════════════════════════════
    
    def generate_summary_report(self) -> None:
        """Generate immunization summary report."""
        print("\n" + "─" * 60)
        print("  GENERATE SUMMARY REPORT")
        print("─" * 60)
        
        try:
            records = self.db.find()
            if not records:
                print("  No records available for report generation.")
                return
            
            filename = f"reports/summary_{datetime.date.today()}.txt"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write("╔" + "═" * 58 + "╗\n")
                f.write("║" + " " * 8 + "HEALTH CHAIN - IMMUNIZATION SUMMARY REPORT" + " " * 7 + "║\n")
                f.write("╚" + "═" * 58 + "╝\n\n")
                
                f.write(f"Generated: {datetime.datetime.now().strftime('%B %d, %Y at %H:%M:%S')}\n")
                f.write("─" * 60 + "\n\n")
                
                f.write(f"TOTAL VACCINATION RECORDS: {len(records)}\n\n")
                
                # Vaccine-wise distribution
                vaccine_counts = {}
                for r in records:
                    vt = r["vaccine_type"]
                    vaccine_counts[vt] = vaccine_counts.get(vt, 0) + 1
                
                f.write("VACCINE-WISE DISTRIBUTION:\n")
                f.write("─" * 40 + "\n")
                for vac, cnt in sorted(vaccine_counts.items()):
                    percentage = (cnt / len(records)) * 100
                    f.write(f"  {vac:<25} : {cnt:>3} doses ({percentage:>5.1f}%)\n")
                
                # Age group analysis
                age_groups = {}
                for r in records:
                    rec_obj = VaccinationRecord(**r)
                    ag = rec_obj.get_age_group()
                    age_groups[ag] = age_groups.get(ag, 0) + 1
                
                f.write("\n\nAGE GROUP DISTRIBUTION:\n")
                f.write("─" * 40 + "\n")
                age_order = ["Infant", "Toddler", "Child", "Adolescent", "Adult", "Senior"]
                for ag in age_order:
                    if ag in age_groups:
                        cnt = age_groups[ag]
                        percentage = (cnt / len(records)) * 100
                        f.write(f"  {ag:<25} : {cnt:>3} ({percentage:>5.1f}%)\n")
                
                # Monthly distribution
                monthly = {}
                for r in records:
                    month = r["vaccination_date"][:7]
                    monthly[month] = monthly.get(month, 0) + 1
                
                f.write("\n\nMONTHLY IMMUNIZATION TREND:\n")
                f.write("─" * 40 + "\n")
                for month in sorted(monthly):
                    cnt = monthly[month]
                    f.write(f"  {month} : {cnt} vaccination(s)\n")
                
                # Statistics
                ages = [r["age"] for r in records]
                f.write("\n\nAGE STATISTICS:\n")
                f.write("─" * 40 + "\n")
                f.write(f"  Average Age    : {sum(ages)/len(ages):.1f} years\n")
                f.write(f"  Minimum Age    : {min(ages)} years\n")
                f.write(f"  Maximum Age    : {max(ages)} years\n")
                
                # Dose distribution
                doses = {}
                for r in records:
                    d = r["dose_number"]
                    doses[d] = doses.get(d, 0) + 1
                
                f.write("\n\nDOSE DISTRIBUTION:\n")
                f.write("─" * 40 + "\n")
                for dose in sorted(doses.keys()):
                    cnt = doses[dose]
                    f.write(f"  Dose {dose} : {cnt} records\n")
                
                # Individual records
                f.write("\n\nDETAILED RECORDS:\n")
                f.write("─" * 60 + "\n")
                f.write(f"{'ID':<12} {'Name':<18} {'Age':<5} {'Vaccine':<18} {'Dose':<6}\n")
                f.write("─" * 60 + "\n")
                for r in records:
                    f.write(f"{r['beneficiary_id']:<12} {r['name']:<18} {r['age']:<5} "
                            f"{r['vaccine_type']:<18} {r['dose_number']:<6}\n")
                
                f.write("\n" + "╔" + "═" * 58 + "╗\n")
                f.write("║" + " " * 18 + "END OF REPORT" + " " * 28 + "║\n")
                f.write("╚" + "═" * 58 + "╝\n")
            
            print(f"\n  ✓ Summary report generated successfully!")
            print(f"  File: {filename}")
        
        except Exception as e:
            print(f"  [✗] Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  A N A L Y T I C S - DATA ANALYSIS & VISUALIZATION
    # ══════════════════════════════════════════════════════════
    
    def show_analytics(self) -> None:
        """Perform comprehensive analytics and generate visualizations."""
        print("\n" + "─" * 60)
        print("  ANALYTICS & VISUALIZATION")
        print("─" * 60)
        
        records = self.db.find()
        if len(records) < 2:
            print("  [!] Need at least 2 records for analytics.")
            return
        
        try:
            df = pd.DataFrame(records)
            df["vaccination_date"] = pd.to_datetime(df["vaccination_date"])
            df["month"] = df["vaccination_date"].dt.to_period("M").astype(str)
            
            # Add age group column
            df["age_group"] = df["age"].apply(self._get_age_group)
            
            # Print statistics
            print("\n  ┌─ STATISTICAL SUMMARY ─────────────────────────────────┐")
            print(f"  │ Total Vaccinations        : {len(df):<40} │")
            print(f"  │ Unique Beneficiaries      : {df['beneficiary_id'].nunique():<40} │")
            print(f"  │ Unique Vaccines           : {df['vaccine_type'].nunique():<40} │")
            print(f"  │ Average Age               : {df['age'].mean():<40.1f} │")
            print(f"  │ Age Min - Max             : {df['age'].min()} - {df['age'].max():<41} │")
            print(f"  │ Average Dose Number       : {df['dose_number'].mean():<40.1f} │")
            print("  └─────────────────────────────────────────────────────────┘")
            
            print("\n  ┌─ VACCINE DISTRIBUTION ────────────────────────────────┐")
            vaccine_dist = df['vaccine_type'].value_counts()
            for vaccine, count in vaccine_dist.items():
                pct = (count / len(df)) * 100
                bar = "█" * int(pct / 5)
                print(f"  │ {vaccine:<25} : {count:>2} ({pct:>5.1f}%) {bar:<20} │")
            print("  └─────────────────────────────────────────────────────────┘")
            
            print("\n  ┌─ AGE GROUP DISTRIBUTION ──────────────────────────────┐")
            age_dist = df['age_group'].value_counts()
            age_order = ["Infant", "Toddler", "Child", "Adolescent", "Adult", "Senior"]
            for ag in age_order:
                if ag in age_dist.index:
                    count = age_dist[ag]
                    pct = (count / len(df)) * 100
                    bar = "█" * int(pct / 5)
                    print(f"  │ {ag:<25} : {count:>2} ({pct:>5.1f}%) {bar:<20} │")
            print("  └─────────────────────────────────────────────────────────┘")
            
            # Generate visualizations
            self._generate_charts(df)
            
        except Exception as e:
            print(f"  [✗] Analytics Error: {e}")
    
    def _get_age_group(self, age: int) -> str:
        """Classify age into groups."""
        if age < 1:
            return "Infant"
        elif age < 5:
            return "Toddler"
        elif age < 13:
            return "Child"
        elif age < 18:
            return "Adolescent"
        elif age < 65:
            return "Adult"
        else:
            return "Senior"
    
    def _generate_charts(self, df: pd.DataFrame) -> None:
        """Generate and save visualization charts."""
        try:
            fig = plt.figure(figsize=(16, 12))
            fig.suptitle("Health Chain - Vaccination Analytics Dashboard", 
                        fontsize=16, fontweight="bold", y=0.98)
            gs = fig.add_gridspec(3, 2, hspace=0.35, wspace=0.3)
            
            # Chart 1: Vaccine-wise Distribution (Bar Chart)
            ax1 = fig.add_subplot(gs[0, 0])
            vaccine_counts = df["vaccine_type"].value_counts()
            colors_vaccines = plt.cm.Set3(range(len(vaccine_counts)))
            ax1.bar(range(len(vaccine_counts)), vaccine_counts.values, color=colors_vaccines, edgecolor='black')
            ax1.set_xticks(range(len(vaccine_counts)))
            ax1.set_xticklabels(vaccine_counts.index, rotation=45, ha='right')
            ax1.set_title("Vaccine-wise Distribution", fontweight='bold')
            ax1.set_ylabel("Number of Doses")
            ax1.grid(axis='y', alpha=0.3)
            for i, v in enumerate(vaccine_counts.values):
                ax1.text(i, v + 0.1, str(v), ha='center', fontweight='bold')
            
            # Chart 2: Monthly Trend (Line Chart)
            ax2 = fig.add_subplot(gs[0, 1])
            monthly = df.groupby("month").size()
            ax2.plot(range(len(monthly)), monthly.values, marker='o', linewidth=2.5, 
                    markersize=8, color='#2196F3', markerfacecolor='#E91E63')
            ax2.fill_between(range(len(monthly)), monthly.values, alpha=0.2, color='#2196F3')
            ax2.set_xticks(range(len(monthly)))
            ax2.set_xticklabels(monthly.index, rotation=45, ha='right')
            ax2.set_title("Monthly Immunization Trend", fontweight='bold')
            ax2.set_ylabel("Number of Vaccinations")
            ax2.grid(True, alpha=0.3)
            for i, v in enumerate(monthly.values):
                ax2.text(i, v + 0.1, str(v), ha='center', fontweight='bold')
            
            # Chart 3: Age Group Distribution (Pie Chart)
            ax3 = fig.add_subplot(gs[1, 0])
            age_dist = df['age_group'].value_counts()
            age_order = ["Infant", "Toddler", "Child", "Adolescent", "Adult", "Senior"]
            age_dist_ordered = age_dist.reindex([ag for ag in age_order if ag in age_dist.index])
            colors_age = ['#FFB3B3', '#FFD9B3', '#FFFFB3', '#B3FFB3', '#B3D9FF', '#D9B3FF']
            wedges, texts, autotexts = ax3.pie(age_dist_ordered.values, labels=age_dist_ordered.index,
                                               autopct='%1.1f%%', colors=colors_age, startangle=90)
            ax3.set_title("Age Group Distribution", fontweight='bold')
            for autotext in autotexts:
                autotext.set_color('black')
                autotext.set_fontweight('bold')
            
            # Chart 4: Dose Distribution (Bar Chart)
            ax4 = fig.add_subplot(gs[1, 1])
            dose_dist = df['dose_number'].value_counts().sort_index()
            ax4.bar(dose_dist.index, dose_dist.values, color='#4CAF50', edgecolor='black')
            ax4.set_xlabel('Dose Number')
            ax4.set_ylabel('Count')
            ax4.set_title("Dose-wise Distribution", fontweight='bold')
            ax4.grid(axis='y', alpha=0.3)
            for i, (dose, count) in enumerate(zip(dose_dist.index, dose_dist.values)):
                ax4.text(dose, count + 0.1, str(count), ha='center', fontweight='bold')
            
            # Chart 5: Age Distribution (Histogram)
            ax5 = fig.add_subplot(gs[2, 0])
            ax5.hist(df['age'], bins=15, color='#FF9800', edgecolor='black', alpha=0.7)
            ax5.set_xlabel('Age (years)')
            ax5.set_ylabel('Frequency')
            ax5.set_title("Age Distribution Histogram", fontweight='bold')
            ax5.axvline(df['age'].mean(), color='red', linestyle='--', linewidth=2, label=f"Mean: {df['age'].mean():.1f}")
            ax5.legend()
            ax5.grid(axis='y', alpha=0.3)
            
            # Chart 6: Summary Table
            ax6 = fig.add_subplot(gs[2, 1])
            ax6.axis('off')
            summary_data = [
                ["Metric", "Value"],
                ["Total Records", str(len(df))],
                ["Unique Beneficiaries", str(df['beneficiary_id'].nunique())],
                ["Avg Age", f"{df['age'].mean():.1f} years"],
                ["Age Range", f"{df['age'].min()}-{df['age'].max()} years"],
                ["Vaccines Used", str(df['vaccine_type'].nunique())],
                ["Avg Dose", f"{df['dose_number'].mean():.1f}"],
                ["Date Range", f"{df['vaccination_date'].min().date()} to {df['vaccination_date'].max().date()}"],
            ]
            
            table = ax6.table(cellText=summary_data, cellLoc='left', loc='center',
                            colWidths=[0.5, 0.5], bbox=[0, 0, 1, 1])
            table.auto_set_font_size(False)
            table.set_fontsize(10)
            table.scale(1, 2)
            
            # Style header row
            for i in range(2):
                table[(0, i)].set_facecolor('#2196F3')
                table[(0, i)].set_text_props(weight='bold', color='white')
            
            # Style alternate rows
            for i in range(1, len(summary_data)):
                for j in range(2):
                    if i % 2 == 0:
                        table[(i, j)].set_facecolor('#F5F5F5')
                    else:
                        table[(i, j)].set_facecolor('#FFFFFF')
            
            plt.savefig("charts/vaccination_analytics_dashboard.png", dpi=150, bbox_inches='tight')
            plt.close()
            
            print("\n  ✓ Analytics dashboard saved: charts/vaccination_analytics_dashboard.png")
        
        except Exception as e:
            print(f"  [✗] Chart generation error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  U P C O M I N G   V A C C I N A T I O N S
    # ══════════════════════════════════════════════════════════
    
    def check_due_vaccinations(self) -> None:
        """Display vaccinations due in the next 30 days."""
        print("\n" + "─" * 90)
        print("  UPCOMING DUE VACCINATIONS (Next 30 Days)")
        print("─" * 90)
        
        try:
            records = self.db.find()
            today = datetime.date.today()
            soon = today + datetime.timedelta(days=30)
            due_list = []
            
            for r in records:
                nd = datetime.datetime.strptime(r["next_due_date"], "%Y-%m-%d").date()
                if today <= nd <= soon:
                    days_left = (nd - today).days
                    due_list.append((r, days_left))
            
            if not due_list:
                print("  No vaccinations due in the next 30 days.")
            else:
                due_list.sort(key=lambda x: x[1])
                print(f"\n  {'ID':<12} {'Name':<18} {'Vaccine':<16} {'Due Date':<12} {'Days Left':<12} {'Status'}")
                print("  " + "─" * 86)
                
                for r, days in due_list:
                    status = "🔴 URGENT" if days <= 7 else "🟡 SOON" if days <= 14 else "🟢 UPCOMING"
                    print(f"  {r['beneficiary_id']:<12} {r['name']:<18} {r['vaccine_type']:<16} "
                          f"{r['next_due_date']:<12} {days:<12} {status}")
                
                print("  " + "─" * 86)
                print(f"\n  Total due: {len(due_list)} | Urgent (≤7 days): {sum(1 for _, d in due_list if d <= 7)} | "
                      f"Soon (8-14 days): {sum(1 for _, d in due_list if 8 <= d <= 14)}")
        
        except Exception as e:
            print(f"  [✗] Error: {e}")
    
    # ══════════════════════════════════════════════════════════
    #  S A M P L E   D A T A   L O A D E R
    # ══════════════════════════════════════════════════════════
    
    def load_sample_data(self) -> None:
        """Load sample vaccination records into database."""
        print("\n" + "-" * 60)
        print("  LOADING SAMPLE DATA")
        print("-" * 60)
        
        sample_records = [
            # COVID-19 records
            ("HC001", "Arjun Kumar", 28, "COVID-19", 1, "2026-01-05", "2026-02-05"),
            ("HC002", "Priya Sharma", 32, "COVID-19", 2, "2026-01-20", "2026-07-20"),
            ("HC003", "Rahul Patel", 25, "COVID-19", 3, "2026-02-10", "2027-02-10"),
            
            # Polio records
            ("HC004", "Meena Devi", 3, "Polio", 1, "2026-01-15", "2026-02-15"),
            ("HC005", "Ravi Krishnan", 5, "Polio", 2, "2026-02-01", "2026-03-01"),
            
            # DPT records
            ("HC006", "Anjali S", 2, "DPT", 1, "2026-02-20", "2026-03-25"),
            ("HC007", "Karthik V", 4, "DPT", 2, "2026-03-10", "2026-04-10"),
            ("HC008", "Lakshmi R", 6, "DPT", 3, "2026-03-28", "2027-03-28"),
            
            # Hepatitis-B
            ("HC009", "Suresh Babu", 45, "Hepatitis-B", 1, "2026-02-05", "2026-03-05"),
            ("HC010", "Divya K", 35, "Hepatitis-B", 2, "2026-03-15", "2026-09-15"),
            
            # MMR
            ("HC011", "Neha Singh", 8, "MMR", 1, "2026-03-01", "2027-03-01"),
            ("HC012", "Rohan Sharma", 10, "MMR", 1, "2026-03-20", "2027-03-20"),
            
            # BCG
            ("HC013", "Baby Priya", 1, "BCG", 1, "2026-01-10", "2027-01-10"),
            ("HC014", "Baby Arjun", 1, "BCG", 1, "2026-02-15", "2027-02-15"),
            
            # Varicella
            ("HC015", "Maya Patel", 15, "Varicella", 1, "2026-03-05", "2026-04-05"),
            ("HC016", "Aditya K", 12, "Varicella", 1, "2026-02-28", "2026-03-28"),
            
            # Hepatitis-A
            ("HC017", "Vikram R", 18, "Hepatitis-A", 1, "2026-01-25", "2026-02-25"),
            ("HC018", "Priya V", 20, "Hepatitis-A", 1, "2026-03-10", "2026-04-10"),
            
            # Typhoid
            ("HC019", "Ramesh K", 55, "Typhoid", 1, "2026-03-01", "2027-03-01"),
            ("HC020", "Shyam B", 60, "Typhoid", 1, "2026-02-10", "2027-02-10"),
        ]
        
        count = 0
        already_exists = 0
        
        for record_data in sample_records:
            bid = record_data[0]
            if not self.db.find_one({"beneficiary_id": bid}):
                try:
                    record = VaccinationRecord(*record_data)
                    self.db.insert_one(record.to_dict())
                    count += 1
                except ValueError as e:
                    print(f"  [!] Skipped {bid}: {e}")
            else:
                already_exists += 1
        
        print(f"\n  ✓ Sample data loaded!")
        print(f"    New records added: {count}")
        print(f"    Already existing: {already_exists}")
        print(f"    Total records in database: {self.db.count_documents()}")


# ─────────────────────────────────────────────────────────────
#  MENU INTERFACE
# ─────────────────────────────────────────────────────────────

def display_banner() -> None:
    """Display application banner."""
    print("\n")
    print("╔" + "═" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "  HEALTH CHAIN - Digital Vaccination & Immunization Tracker".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("║" + "  Student: Akshayakumar M | Reg No: 722825106013".center(68) + "║")
    print("║" + "  Course: U23CS382 - Python Programming | Year: 2025-2026".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "═" * 68 + "╝\n")


def display_menu() -> str:
    """Display main menu and get user choice."""
    print("\n" + "┏" + "━" * 60 + "┓")
    print("┃" + "  MAIN MENU".center(60) + "┃")
    print("┠" + "─" * 60 + "┨")
    print("┃  1. Add New Vaccination Record                           ┃")
    print("┃  2. View All Records                                     ┃")
    print("┃  3. Search Record by ID                                  ┃")
    print("┃  4. Search Records by Name                               ┃")
    print("┃  5. Update Record                                        ┃")
    print("┃  6. Delete Record                                        ┃")
    print("┃  7. Generate Vaccination Certificate                     ┃")
    print("┃  8. Generate Summary Report                              ┃")
    print("┃  9. Analytics & Visualization                            ┃")
    print("┃  10. Upcoming Due Vaccinations                           ┃")
    print("┃  11. Load Sample Data                                    ┃")
    print("┃  Q. Quit                                                 ┃")
    print("┗" + "━" * 60 + "┛")
    
    choice = input("  Enter your choice: ").strip().upper()
    return choice


def main():
    """Main application loop."""
    display_banner()
    
    # Determine which database to use
    use_mongo = input("  Use MongoDB? (yes/no, default=yes): ").strip().lower()
    if use_mongo == "" or use_mongo == "yes":
        use_mongo = True
    else:
        use_mongo = False
    app = HealthChain(use_mongodb=use_mongo)
    
    menu_options = {
        "1": ("Add Vaccination Record", app.add_record),
        "2": ("View All Records", app.view_all_records),
        "3": ("Search by ID", app.search_record_by_id),
        "4": ("Search by Name", app.search_record_by_name),
        "5": ("Update Record", app.update_record),
        "6": ("Delete Record", app.delete_record),
        "7": ("Generate Certificate", app.generate_certificate),
        "8": ("Generate Report", app.generate_summary_report),
        "9": ("Analytics", app.show_analytics),
        "10": ("Check Due Dates", app.check_due_vaccinations),
        "11": ("Load Sample Data", app.load_sample_data),
    }
    
    while True:
        choice = display_menu()
        
        if choice == "Q":
            print("\n  Thank you for using Health Chain! Goodbye.\n")
            break
        elif choice in menu_options:
            try:
                menu_options[choice][1]()
            except Exception as e:
                print(f"\n  [✗] Unexpected error: {e}")
                print("     Please try again.")
        else:
            print("  [!] Invalid choice. Please enter a valid option.")


if __name__ == "__main__":
    main()
