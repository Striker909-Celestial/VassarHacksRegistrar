import json, random, names_generator

HOW_MANY_STUDENTS = 2500

courses = []
with open("courses.json", "r") as course_file:
    courses = json.load(course_file)

students = {}
for student_num in range(HOW_MANY_STUDENTS):
    majors = set()
    correlates = set()
    for i in range(random.choice([0, 0, 1, 1, 1, 1, 1, 2])):
        random_course = random.choice(list(courses.values()))
        random_dept = random.choice(random_course["dept"])
        majors.add(random_dept)
    for i in range(random.choice([0, 0, 1, 1, 2])):
        random_course = random.choice(list(courses.values()))
        random_dept = random.choice(random_course["dept"])
        if random_dept not in majors: correlates.add(random_dept)

    course_weights = {}
    for (i, course) in courses.items():
        course_weights[i] = course["cap"]
        for dept in course["dept"]:
            if dept in majors: course_weights[i] *= 150
            if dept in correlates: course_weights[i] *= 100
    
    goal_creds = random.triangular(7, 10) // 2
    rankings = {}
    spec_perms = []
    creds = 0.0
    year = random.randint(1, 4)
    points = 16 if year < 3 else 20
    while creds <= goal_creds * 2:
        id = random.choices(list(course_weights.keys()), weights=list(course_weights.values()))[0]
        if id in list(rankings.keys()): continue
        
        current_creds = float(courses[id]["credits"])
        creds += current_creds

        points_used = 0
        if (random.random() < 0.15 and points >= 2): 
            spec_perms.append(id)
            points_used = 2
        else: points_used = min(points, round(random.triangular(1, points, 5)))
        points -= points_used
        rankings[id] = points_used

    rules = []
    for i in range(round(random.triangular(0, 3, 1))):
        rule = {
            "courses": [],
            "max_num": random.choice([1, 1, 2])
        }
        for j in range(random.randint(1, 5)):
            random_course = random.choice(list(rankings.keys()))
            if random_course not in rule["courses"]: rule["courses"].append(random_course)
        if len(rule["courses"]) > rule["max_num"]: rules.append(rule)

    student = {
        "id": 998000000 + student_num,
        "name": names_generator.generate_name(style='capital'),
        "year": year,
        "major": list(majors),
        "corr": list(correlates),
        "credits": goal_creds,
        "spec_perms": spec_perms,
        "rankings": rankings,
        "rules": rules,
    }
    students[str(998000000 + student_num)] = (student)

with open("student_data/students.json", "a") as student_file:
  student_file.write(json.dumps(students, indent=4))