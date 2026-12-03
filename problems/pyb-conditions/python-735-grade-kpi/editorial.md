## Approach

1. Test from the highest threshold down.
2. Use `>=` so a value on the boundary gets the higher grade.

## Reference solution

```python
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
```

## Common mistakes

- uses > at the boundaries: exactly 100% becomes B
- compares with 100 / 90 / 75 as if the values were percents

## Try it yourself

Close this tab, rewrite `kpi_grades` from memory, **Run** it on the sample data and **Submit**.
