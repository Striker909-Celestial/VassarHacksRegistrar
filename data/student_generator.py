import json, random

HOW_MANY_STUDENTS = 10

courses = []
with open("courses.json", "r") as course_file:
    courses = json.load(course_file)
students = []
for i in range(HOW_MANY_STUDENTS):
    majors = set()
    correlates = set()
    for i in range(random.choice([1, 1, 2])):
        random_course = random.choice(list(courses.values()))
        random_dept = random.choice(random_course["dept"])
        majors.add(random_dept)
    for i in range(random.choice([0, 1, 1, 2])):
        random_course = random.choice(list(courses.values()))
        random_dept = random.choice(random_course["dept"])
        if random_dept not in majors: correlates.add(random_dept)

    course_weights = {}
    for (i, course) in courses.items():
        course_weights[i] = course["cap"]
        for dept in course["dept"]:
            if dept in majors: course_weights[i] *= 150
            if dept in correlates: course_weights[i] *= 100
    
    goal_creds = random.randint(7, 10) * 0.5
    rankings = {}
    spec_perms = []
    creds = 0.0
    year = random.randint(1, 4)
    points = 12 if year < 3 else 15
    while creds < goal_creds:
        id = random.choices(list(courses.keys()), weights=course_weights)[0]
        if (random.random() < 0.1): spec_perms.append(id)
        points_used = min(points, round(random.triangular(0, points, 3)))
        points -= points_used
        rankings["id"] = points_used
        creds -= float(courses["id"]["credits"])

    rules = []
    for i in range(round(random.triangular(0, 4, 1))):
        rule = {
            "courses": [],
            "max_num": random.choice([1, 1, 2])
        }
        for j in range(random.randint(1, 4)):
            rule["courses"].append(random.choice(rankings.keys()))
        rules.append(rule)

    student = {
        "id": 998000000 + i,
        "name": "Student #" + i,
        "year": year,
        "major": list(majors),
        "corr": list(correlates),
        "credits": creds,
        "spec_perms": spec_perms,
        "rankings": rankings,
        "rules": rules,
    }
    students.append(student)

with open("students.json", "a") as student_file:
  student_file.write(json.dumps(students, indent=4))