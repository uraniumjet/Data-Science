import pandas as pd
import numpy as np

# Set deterministic engine seed
np.random.seed(42)

# 1. Base Profiles Matrix (Confidential Registry Data)
students_data = {
    'student_id': range(101, 201),
    'student_name': [f"Student_{i}" for i in range(101, 201)],
    'contact_number': [f"+91-98765-{i}01" for i in range(101, 201)],
    'academic_status': np.random.choice(['Active', 'Probation', 'On Leave'], size=100, p=[0.85, 0.10, 0.05])
}
df_students = pd.DataFrame(students_data)

# 2. Academic Transcripts Matrix (Multi-Semester Records)
# Simulating 4 semesters, 3 core technical subjects per student
semesters = ['Semester 1', 'Semester 2']
subjects = ['Machine Learning', 'Cyber Security', 'Advanced Databases']

transcript_rows = []
for student in range(101, 201):
    for sem in semesters:
        for sub in subjects:
            transcript_rows.append({
                'student_id': student,
                'semester': sem,
                'subject': sub,
                'exam_grade': np.random.randint(40, 100), # Numerical grade out of 100
                'attendance_pct': np.random.uniform(60.0, 100.0) # Attendance percentage
            })

df_transcripts = pd.DataFrame(transcript_rows)

print("--- Portal Engine Online ---")


risk_students = df_transcripts[(df_transcripts['attendance_pct'] < 75.0) | (df_transcripts['exam_grade'] < 50)]

# General syntax template to guide your implementation:
course_metrics = df_transcripts.groupby(['semester', 'subject']).agg({
    'exam_grade': 'mean',
    'attendance_pct': 'mean'
}).sort_values(by='exam_grade', ascending=True)

linked_df = pd.merge(df_students, df_transcripts, on = 'student_id')

# Reshaping the matrix into a clean departmental dashboard
portal_dashboard = linked_df.pivot_table(
    values='exam_grade', 
    index='student_name', 
    columns='subject', 
    aggfunc='mean'
)

print("\n--- Final Departmental Academic Dashboard Grid ---")
print(portal_dashboard.head(10))