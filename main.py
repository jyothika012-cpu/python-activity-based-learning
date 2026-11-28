import zipfile
import os

python_code = '''class Student:
    def __init__(self, name, aggregate, subjects, attendance, income):
        self.name = name
        self.aggregate = aggregate
        self.subjects = subjects  # List of subject marks
        self.attendance = attendance
        self.income = income
        self.rank = None

def allocate_scholarships(students):
    eligible = []
    
    # Threshold Constants
    MIN_AGGREGATE = 75.0
    MIN_SUBJECT_MARK = 60.0
    MIN_ATTENDANCE = 85.0
    MAX_INCOME = 300000.0
    
    print("--- Screening Applicants ---")
    for student in students:
        passed_subjects = all(mark >= MIN_SUBJECT_MARK for mark in student.subjects)
        is_eligible = (
            student.aggregate >= MIN_AGGREGATE and
            passed_subjects and
            student.attendance >= MIN_ATTENDANCE and
            student.income <= MAX_INCOME
        )
        
        if is_eligible:
            eligible.append(student)
            print(f"[Eligible] {student.name}")
        else:
            print(f"[Rejected] {student.name} - Criteria not met")
            
    # Multi-criteria sorting for tie resolution
    # 1. Higher aggregate marks (descending)
    # 2. Higher attendance percentage (descending)
    # 3. Lower annual family income (ascending)
    eligible.sort(key=lambda x: (-x.aggregate, -x.attendance, x.income))
    
    # Assign Ranks
    for rank, student in enumerate(eligible, start=1):
        student.rank = rank
        
    return eligible

if __name__ == "__main__":
    applicants = [
        Student("Alice Smith", 88.5, [85, 90, 88, 92], 90.0, 250000.0),
        Student("Bob Jones", 88.5, [70, 75, 80, 85], 95.0, 200000.0),  # Tie in aggregate, higher attendance
        Student("Charlie Brown", 65.0, [60, 65, 70, 72], 80.0, 150000.0), # Fails aggregate & attendance
        Student("Diana Prince", 92.0, [90, 95, 91, 94], 92.0, 180000.0),
        Student("Evan Wright", 80.0, [55, 70, 80, 75], 88.0, 220000.0)   # Fails subject minimum (55)
    ]
    
    ranked_students = allocate_scholarships(applicants)
    
    print("\\n=== Final Scholarship Allocation Ranking ===")
    print(f"{'Rank':<6}{'Name':<18}{'Aggregate':<12}{'Attendance':<12}{'Income':<12}")
    print("-" * 60)
    for s in ranked_students:
        print(f"{s.rank:<6}{s.name:<18}{s.aggregate:<12}{s.attendance:<12}{s.income:<12}")
'''

readme_content = '''# Python-Activity-Based-Learning

Repository for Python Activity-Based Learning case studies.

## Case Study 1: University Scholarship Allocation

### Problem Statement
Design an automated University Scholarship Allocation system that processes student applicant records, evaluates eligibility based on aggregate marks, subject-wise minimum scores, attendance percentage, and annual family income criteria, ranks eligible students, and resolves ties using predefined rules.

### Objectives
* Automate candidate screening based on academic and financial thresholds.
* Rank eligible applicants accurately using multi-key sorting.
* Resolve score ties deterministically via attendance and income.

### Files
* `scholarship_allocation.py`: Python implementation of the scholarship allocation system.

### Execution
Run the script using Python 3:
```bash
python scholarship_allocation.py
