def calculate_average_score(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)
