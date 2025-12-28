def add_grade_record(gradebook, student_id, midterm, project, final):
    # Calculations based on weights
    weighted_score = (midterm * 0.30) + (project * 0.30) + (final * 0.40)
    
    gradebook[student_id] = {
        "midterm": midterm,
        "project": project,
        "final": final,
        "total": weighted_score
    }