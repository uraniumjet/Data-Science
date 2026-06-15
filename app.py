from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import pandas as pd
import numpy as np
import uvicorn

app = FastAPI(title="Uranium Jet Portal Engine")
templates = Jinja2Templates(directory="templates")

# --- CORE DATA PROCESSING ENGINE ---
def get_processed_data():
    np.random.seed(42)
    
    # 1. Base Profiles
    df_students = pd.DataFrame({
        'student_id': range(101, 201),
        'student_name': [f"Student_{i}" for i in range(101, 201)],
        'contact_number': [f"+91-98765-{i}01" for i in range(101, 201)],
        'academic_status': np.random.choice(['Active', 'Probation', 'On Leave'], size=100, p=[0.85, 0.10, 0.05])
    })

    # 2. Transcripts Matrix
    semesters = ['Semester 1', 'Semester 2']
    subjects = ['Machine Learning', 'Cyber Security', 'Advanced Databases']
    
    transcript_rows = []
    for student in range(101, 201):
        for sem in semesters:
            for sub in subjects:
                transcript_rows.append({
                    'student_id': student, 'semester': sem, 'subject': sub,
                    'exam_grade': np.random.randint(40, 100),
                    'attendance_pct': round(np.random.uniform(60.0, 100.0), 2)
                })
    df_transcripts = pd.DataFrame(transcript_rows)
    
    # 3. Merge Datasets securely
    linked_df = pd.merge(df_students, df_transcripts, on='student_id')
    return linked_df

# --- WEB UI ROUTE ---
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    df = get_processed_data()
    
    # Task 1: Academic Risks (Attendance < 75% OR Grade < 50)
    risk_df = df[(df['attendance_pct'] < 75.0) | (df['exam_grade'] < 50)]
    risk_records = risk_df.head(10).to_dict(orient='records') # Slice top 10 for dashboard display
    
    # Task 2: Course Performance (Group By)
    course_metrics = df.groupby(['semester', 'subject']).agg({
        'exam_grade': 'mean',
        'attendance_pct': 'mean'
    }).sort_values(by='exam_grade', ascending=True).reset_index()
    
    # Format floats nicely for UI display
    course_metrics['exam_grade'] = course_metrics['exam_grade'].round(1)
    course_metrics['attendance_pct'] = course_metrics['attendance_pct'].round(1)
    course_records = course_metrics.to_dict(orient='records')
    
    # Task 3: The Pivot Table Dashboard Matrix
    pivot_df = df.pivot_table(values='exam_grade', index='student_name', columns='subject', aggfunc='mean').round(1)
    pivot_headers = ['Student Name'] + list(pivot_df.columns)
    pivot_records = [[index] + list(row) for index, row in zip(pivot_df.index[:15], pivot_df.values)] # Top 15 records

    # New safe line
    return templates.TemplateResponse(
        request=request, 
        name="dashboard.html", 
        context={
            "risks": risk_records,
            "courses": course_records,
            "pivot_headers": pivot_headers,
            "pivot_records": pivot_records
        }
    )
    
if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)