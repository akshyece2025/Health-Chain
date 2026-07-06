# -*- coding: utf-8 -*-
"""
============================================================
  HEALTH CHAIN - Digital Vaccination & Immunization Tracker
  Student  : Akshayakumar M  |  Reg No : 722825106013
  Course   : U23CS382 - Python Programming  |  I ECE A
  Academic Year: 2025-2026
============================================================
"""

import json
import os
import datetime
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

# ─────────────────────────────────────────────────────────────
#  DATABASE LAYER (MockDB simulates MongoDB)
# ─────────────────────────────────────────────────────────────

DB_FILE = "health_chain_db.json"

class MockDB:
    def __init__(self):
        self._load()

    def _load(self):
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r", encoding="utf-8") as f:
                self._data = json.load(f)
        else:
            self._data = []

    def _save(self):
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def insert_one(self, document):
        self._data.append(document)
        self._save()
        return document

    def find(self, query=None):
        if not query:
            return list(self._data)
        result = []
        for doc in self._data:
            match = all(doc.get(k) == v for k, v in query.items())
            if match:
                result.append(doc)
        return result

    def find_one(self, query):
        results = self.find(query)
        return results[0] if results else None

    def update_one(self, query, update):
        for doc in self._data:
            if all(doc.get(k) == v for k, v in query.items()):
                doc.update(update.get("$set", {}))
                self._save()
                return True
        return False

    def delete_one(self, query):
        for i, doc in enumerate(self._data):
            if all(doc.get(k) == v for k, v in query.items()):
                self._data.pop(i)
                self._save()
                return True
        return False


# ─────────────────────────────────────────────────────────────
#  OOP: VaccinationRecord class
# ─────────────────────────────────────────────────────────────

class VaccinationRecord:
    def __init__(self, beneficiary_id, name, age, vaccine_type,
                 dose_number, vaccination_date, next_due_date):
        self.__beneficiary_id   = beneficiary_id
        self.__name             = name
        self.__age              = age
        self.__vaccine_type     = vaccine_type
        self.__dose_number      = dose_number
        self.__vaccination_date = vaccination_date
        self.__next_due_date    = next_due_date

    @property
    def beneficiary_id(self):   return self.__beneficiary_id
    @property
    def name(self):             return self.__name
    @property
    def age(self):              return self.__age
    @property
    def vaccine_type(self):     return self.__vaccine_type
    @property
    def dose_number(self):      return self.__dose_number
    @property
    def vaccination_date(self): return self.__vaccination_date
    @property
    def next_due_date(self):    return self.__next_due_date

    def to_dict(self):
        return {
            "beneficiary_id":   self.__beneficiary_id,
            "name":             self.__name,
            "age":              self.__age,
            "vaccine_type":     self.__vaccine_type,
            "dose_number":      self.__dose_number,
            "vaccination_date": self.__vaccination_date,
            "next_due_date":    self.__next_due_date,
        }


# ─────────────────────────────────────────────────────────────
#  OOP: HealthChain main class
# ─────────────────────────────────────────────────────────────

class HealthChain:
    def __init__(self):
        self.db = MockDB()
        Path("reports").mkdir(exist_ok=True)
        Path("charts").mkdir(exist_ok=True)

    # ── CREATE ───────────────────────────────────────────────
    def add_record(self):
        print("\n--- Add Vaccination Record ---")
        try:
            bid = input("  Beneficiary ID   : ").strip().upper()
            if not bid:
                raise ValueError("Beneficiary ID cannot be empty.")
            if self.db.find_one({"beneficiary_id": bid}):
                print("  [!] ID already exists. Use Update to modify.")
                return
            name = input("  Name             : ").strip().title()
            if not name:
                raise ValueError("Name cannot be empty.")
            age = int(input("  Age              : "))
            if age <= 0 or age > 120:
                raise ValueError("Age must be between 1 and 120.")
            print("  Vaccines: COVID-19 | Polio | Hepatitis-B | MMR | DPT | BCG")
            vtype = input("  Vaccine Type     : ").strip()
            if not vtype:
                raise ValueError("Vaccine type cannot be empty.")
            dose = int(input("  Dose Number      : "))
            if dose <= 0:
                raise ValueError("Dose number must be positive.")
            vdate = input("  Vaccination Date (YYYY-MM-DD): ").strip()
            datetime.datetime.strptime(vdate, "%Y-%m-%d")
            ndate = input("  Next Due Date    (YYYY-MM-DD): ").strip()
            datetime.datetime.strptime(ndate, "%Y-%m-%d")
            record = VaccinationRecord(bid, name, age, vtype, dose, vdate, ndate)
            self.db.insert_one(record.to_dict())
            print("  [OK] Record added successfully for", name)
        except ValueError as e:
            print("  [Error] Invalid input:", e)
        except Exception as e:
            print("  [Database Error]", e)

    # ── READ ─────────────────────────────────────────────────
    def view_all_records(self):
        print("\n--- All Vaccination Records ---")
        records = self.db.find()
        if not records:
            print("  No records found.")
            return
        print(f"  {'ID':<12} {'Name':<20} {'Age':<5} {'Vaccine':<15} {'Dose':<6} {'Date':<12} {'Next Due'}")
        print("  " + "-" * 80)
        for r in records:
            print(f"  {r['beneficiary_id']:<12} {r['name']:<20} {r['age']:<5} "
                  f"{r['vaccine_type']:<15} {r['dose_number']:<6} "
                  f"{r['vaccination_date']:<12} {r['next_due_date']}")
        print(f"\n  Total Records: {len(records)}")

    def search_record(self):
        print("\n--- Search Record ---")
        try:
            bid = input("  Enter Beneficiary ID: ").strip().upper()
            rec = self.db.find_one({"beneficiary_id": bid})
            if rec:
                print("\n  -- Record Found --")
                for k, v in rec.items():
                    print(f"  {k.replace('_',' ').title():<22}: {v}")
            else:
                print("  [!] No record found for ID:", bid)
        except Exception as e:
            print("  [Error]", e)

    # ── UPDATE ───────────────────────────────────────────────
    def update_record(self):
        print("\n--- Update Vaccination Record ---")
        try:
            bid = input("  Enter Beneficiary ID to update: ").strip().upper()
            rec = self.db.find_one({"beneficiary_id": bid})
            if not rec:
                print("  [!] No record found for ID:", bid)
                return
            print("  (Press Enter to keep current value)")
            new_dose  = input(f"  New Dose Number  [{rec['dose_number']}] : ").strip()
            new_vdate = input(f"  New Vacc. Date   [{rec['vaccination_date']}] : ").strip()
            new_ndate = input(f"  New Next Due     [{rec['next_due_date']}] : ").strip()
            new_vtype = input(f"  New Vaccine Type [{rec['vaccine_type']}] : ").strip()
            updates = {}
            if new_dose:  updates["dose_number"] = int(new_dose)
            if new_vdate:
                datetime.datetime.strptime(new_vdate, "%Y-%m-%d")
                updates["vaccination_date"] = new_vdate
            if new_ndate:
                datetime.datetime.strptime(new_ndate, "%Y-%m-%d")
                updates["next_due_date"] = new_ndate
            if new_vtype: updates["vaccine_type"] = new_vtype
            if updates:
                self.db.update_one({"beneficiary_id": bid}, {"$set": updates})
                print("  [OK] Record updated successfully!")
            else:
                print("  No changes made.")
        except ValueError as e:
            print("  [Error] Invalid input:", e)
        except Exception as e:
            print("  [Database Error]", e)

    # ── DELETE ───────────────────────────────────────────────
    def delete_record(self):
        print("\n--- Delete Vaccination Record ---")
        try:
            bid = input("  Enter Beneficiary ID to delete: ").strip().upper()
            rec = self.db.find_one({"beneficiary_id": bid})
            if not rec:
                print("  [!] No record found for ID:", bid)
                return
            confirm = input(f"  Confirm delete '{rec['name']}' (yes/no): ").strip().lower()
            if confirm == "yes":
                self.db.delete_one({"beneficiary_id": bid})
                print("  [OK] Record deleted successfully!")
            else:
                print("  Deletion cancelled.")
        except Exception as e:
            print("  [Error]", e)

    # ── FILE HANDLING: Certificate ───────────────────────────
    def generate_certificate(self):
        print("\n--- Generate Vaccination Certificate ---")
        try:
            bid = input("  Enter Beneficiary ID: ").strip().upper()
            rec = self.db.find_one({"beneficiary_id": bid})
            if not rec:
                print("  [!] No record found for ID:", bid)
                return
            filename = f"reports/certificate_{bid}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write("=" * 60 + "\n")
                f.write("      HEALTH CHAIN VACCINATION CERTIFICATE\n")
                f.write("=" * 60 + "\n\n")
                f.write(f"  Certificate No : CERT-{bid}-{rec['dose_number']:02d}\n")
                f.write(f"  Issued Date    : {datetime.date.today()}\n\n")
                f.write("  -- Beneficiary Details --\n")
                f.write(f"  Name           : {rec['name']}\n")
                f.write(f"  Beneficiary ID : {rec['beneficiary_id']}\n")
                f.write(f"  Age            : {rec['age']} years\n\n")
                f.write("  -- Vaccination Details --\n")
                f.write(f"  Vaccine        : {rec['vaccine_type']}\n")
                f.write(f"  Dose Number    : {rec['dose_number']}\n")
                f.write(f"  Date Given     : {rec['vaccination_date']}\n")
                f.write(f"  Next Due Date  : {rec['next_due_date']}\n\n")
                f.write("  This certifies that the above named beneficiary\n")
                f.write("  has successfully received the mentioned vaccine.\n\n")
                f.write("=" * 60 + "\n")
                f.write("      Health Chain - Digital Immunization Tracker\n")
                f.write("=" * 60 + "\n")
            print("  [OK] Certificate saved:", filename)
        except Exception as e:
            print("  [Error]", e)

    # ── FILE HANDLING: Summary Report ────────────────────────
    def generate_summary_report(self):
        print("\n--- Generate Summary Report ---")
        try:
            records = self.db.find()
            if not records:
                print("  No records to generate report.")
                return
            filename = f"reports/summary_{datetime.date.today()}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write("=" * 60 + "\n")
                f.write("    HEALTH CHAIN - IMMUNIZATION SUMMARY REPORT\n")
                f.write(f"    Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
                f.write("=" * 60 + "\n\n")
                f.write(f"  Total Records     : {len(records)}\n")
                vaccine_counts = {}
                for r in records:
                    vt = r["vaccine_type"]
                    vaccine_counts[vt] = vaccine_counts.get(vt, 0) + 1
                f.write("\n  Vaccine-wise Distribution:\n")
                f.write("  " + "-" * 35 + "\n")
                for vac, cnt in sorted(vaccine_counts.items()):
                    f.write(f"  {vac:<25}: {cnt} dose(s)\n")
                monthly = {}
                for r in records:
                    month = r["vaccination_date"][:7]
                    monthly[month] = monthly.get(month, 0) + 1
                f.write("\n  Monthly Vaccination Count:\n")
                f.write("  " + "-" * 35 + "\n")
                for month in sorted(monthly):
                    f.write(f"  {month}  : {monthly[month]} vaccination(s)\n")
                f.write("\n  All Records:\n")
                f.write("  " + "-" * 55 + "\n")
                for r in records:
                    f.write(f"  {r['beneficiary_id']:<10} {r['name']:<18} "
                            f"{r['vaccine_type']:<15} Dose-{r['dose_number']}\n")
                f.write("\n" + "=" * 60 + "\n")
                f.write("              END OF REPORT\n")
                f.write("=" * 60 + "\n")
            print("  [OK] Summary report saved:", filename)
        except Exception as e:
            print("  [Error]", e)

    # ── ANALYTICS ────────────────────────────────────────────
    def show_analytics(self):
        print("\n--- Analytics & Visualization ---")
        records = self.db.find()
        if len(records) < 2:
            print("  [!] Need at least 2 records. Please add more records first.")
            return
        try:
            df = pd.DataFrame(records)
            df["vaccination_date"] = pd.to_datetime(df["vaccination_date"])
            df["month"] = df["vaccination_date"].dt.to_period("M").astype(str)
            print("\n  -- Pandas Summary --")
            print(f"  Total Vaccinations   : {len(df)}")
            print(f"  Unique Beneficiaries : {df['beneficiary_id'].nunique()}")
            print(f"  Average Age          : {df['age'].mean():.1f} years")
            print(f"\n  Vaccine Distribution:\n{df['vaccine_type'].value_counts().to_string()}")
            print(f"\n  Monthly Count:\n{df.groupby('month').size().to_string()}")

            fig, axes = plt.subplots(1, 2, figsize=(12, 5))
            fig.suptitle("Health Chain - Vaccination Analytics", fontsize=14, fontweight="bold")

            vaccine_counts = df["vaccine_type"].value_counts()
            axes[0].bar(vaccine_counts.index, vaccine_counts.values,
                        color=["#2196F3","#4CAF50","#FF9800","#E91E63","#9C27B0","#00BCD4"],
                        edgecolor="white")
            axes[0].set_title("Vaccine-wise Distribution")
            axes[0].set_xlabel("Vaccine Type")
            axes[0].set_ylabel("Number of Doses")
            axes[0].tick_params(axis="x", rotation=15)
            for i, v in enumerate(vaccine_counts.values):
                axes[0].text(i, v + 0.05, str(v), ha="center", fontweight="bold")

            monthly = df.groupby("month").size()
            axes[1].plot(monthly.index, monthly.values,
                         marker="o", color="#2196F3", linewidth=2.5,
                         markersize=8, markerfacecolor="#E91E63")
            axes[1].fill_between(range(len(monthly)), monthly.values, alpha=0.2, color="#2196F3")
            axes[1].set_title("Monthly Immunization Trend")
            axes[1].set_xlabel("Month")
            axes[1].set_ylabel("Number of Vaccinations")
            axes[1].set_xticks(range(len(monthly)))
            axes[1].set_xticklabels(monthly.index, rotation=20)
            for i, v in enumerate(monthly.values):
                axes[1].text(i, v + 0.05, str(v), ha="center", fontweight="bold", color="#E91E63")

            plt.tight_layout()
            chart_file = "charts/vaccination_analytics.png"
            plt.savefig(chart_file, dpi=150, bbox_inches="tight")
            plt.close()
            print("\n  [OK] Charts saved:", chart_file)
        except Exception as e:
            print("  [Analytics Error]", e)

    # ── DUE DATES ────────────────────────────────────────────
    def check_due_vaccinations(self):
        print("\n--- Upcoming Due Vaccinations (Next 30 Days) ---")
        try:
            records = self.db.find()
            today = datetime.date.today()
            soon  = today + datetime.timedelta(days=30)
            due   = []
            for r in records:
                nd = datetime.datetime.strptime(r["next_due_date"], "%Y-%m-%d").date()
                if today <= nd <= soon:
                    due.append((r, (nd - today).days))
            if not due:
                print("  No vaccinations due in the next 30 days.")
            else:
                print(f"  {'ID':<12} {'Name':<20} {'Vaccine':<15} {'Due Date':<12} {'Days Left'}")
                print("  " + "-" * 70)
                for r, d in sorted(due, key=lambda x: x[1]):
                    print(f"  {r['beneficiary_id']:<12} {r['name']:<20} "
                          f"{r['vaccine_type']:<15} {r['next_due_date']:<12} {d} days")
        except Exception as e:
            print("  [Error]", e)

    # ── SAMPLE DATA ──────────────────────────────────────────
    def load_sample_data(self):
        samples = [
            ("HC001","Arjun Kumar",   25,"COVID-19",   1,"2025-01-10","2025-02-10"),
            ("HC002","Priya Sharma",  30,"COVID-19",   2,"2025-01-15","2025-07-15"),
            ("HC003","Ravi Krishnan",  5,"Polio",      3,"2025-02-05","2026-02-05"),
            ("HC004","Meena Devi",     2,"DPT",        1,"2025-02-20","2025-03-25"),
            ("HC005","Suresh Babu",   45,"Hepatitis-B",1,"2025-03-01","2025-04-01"),
            ("HC006","Lakshmi R",      8,"MMR",        1,"2025-03-10","2026-03-10"),
            ("HC007","Karthik V",     28,"COVID-19",   1,"2025-04-05","2025-05-05"),
            ("HC008","Anjali S",      35,"Hepatitis-B",2,"2025-04-20","2025-10-20"),
        ]
        count = 0
        for s in samples:
            if not self.db.find_one({"beneficiary_id": s[0]}):
                self.db.insert_one(VaccinationRecord(*s).to_dict())
                count += 1
        print(f"  [OK] {count} sample record(s) loaded.")


# ─────────────────────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────────────────────

def main():
    print("\n" + "=" * 60)
    print("        HEALTH CHAIN")
    print("   Digital Vaccination & Immunization Tracker")
    print("   Akshayakumar M  |  Reg No: 722825106013")
    print("   Course: U23CS382 - Python Programming")
    print("=" * 60)

    app = HealthChain()

    menu = {
        "1": ("Add Vaccination Record",           app.add_record),
        "2": ("View All Records",                 app.view_all_records),
        "3": ("Search Record by ID",              app.search_record),
        "4": ("Update Record",                    app.update_record),
        "5": ("Delete Record",                    app.delete_record),
        "6": ("Generate Vaccination Certificate", app.generate_certificate),
        "7": ("Generate Summary Report",          app.generate_summary_report),
        "8": ("Analytics and Charts",             app.show_analytics),
        "9": ("Upcoming Due Vaccinations",        app.check_due_vaccinations),
        "0": ("Load Sample Data",                 app.load_sample_data),
        "Q": ("Quit",                             None),
    }

    while True:
        print("\n+--- MAIN MENU -------------------------------------------+")
        for key, (label, _) in menu.items():
            print(f"|  {key}. {label:<46}|")
        print("+---------------------------------------------------------+")

        choice = input("  Enter choice: ").strip().upper()
        if choice == "Q":
            print("\n  Thank you for using Health Chain! Goodbye.\n")
            break
        elif choice in menu and menu[choice][1]:
            menu[choice][1]()
        else:
            print("  [!] Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
