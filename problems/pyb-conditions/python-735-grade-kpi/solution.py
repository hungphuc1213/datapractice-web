def kpi_grades(attainments):
    grades = []
    for a in attainments:
        if a >= 1.0:
            grades.append("A")
        elif a >= 0.9:
            grades.append("B")
        elif a >= 0.75:
            grades.append("C")
        else:
            grades.append("D")
    return grades
