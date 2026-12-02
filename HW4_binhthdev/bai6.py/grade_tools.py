def reports(rows):
    result = []
    for homework, exam in rows:
        if homework > 100:
            homework = 100
        elif homework < 0:
            homework = 0
        if exam > 100:
            exam = 100
        elif exam < 0:
            exam = 0
        score = (4 * homework + 6 * exam) // 10
        if score >= 50:
            a = 'PASS'
        else:
            a = 'FAIL'
        result.append(f"{score}:{a}")
    return result