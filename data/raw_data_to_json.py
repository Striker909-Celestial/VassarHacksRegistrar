import json

def time_str_to_minutes(str):
    hours = int(str[0:2])
    minutes = int(str[2:4])
    pm = 12 if (str[4:6] == "PM" and hours != 12) else 0
    return ((hours + pm) * 60) + minutes

def time_data(line):
    days = line[128:133].strip()
    start = time_str_to_minutes(line[134:140])
    end = time_str_to_minutes(line[141:147])
    sections = []
    for day in days:
        sections.append({
            "day": day,
            "start": start,
            "end": end
        })
    return sections

lines = ""
with open("raw_data.txt") as raw_data:
    lines = raw_data.read().splitlines()

courses = {}
for (i, line) in enumerate(lines):
    if line[0] == " " or line[140] != "-": continue

    credits = float(line[44:47])
    if credits == 0.0: continue #fuck chemistry

    #format time data
    sections = []
    sections += time_data(line)
    #if lab on next line
    if i < len(lines):
        next_line = lines[i+1]
        if next_line[0] == " " and next_line[140] == "-":
            sections += time_data(next_line)

    #make course object
    id = line[192:197]
    course = {
        "id": id,
        "title": line[13:43].strip(),
        "instructor": line[161:191].strip(),
        "dept": line[107:127].strip().replace(" X", "/").split("/"),
        "cap": int(line[53:56].strip()),
        "sections": [sections],
        "credits": credits
    }
    courses[id] = course

#combine duplicates
to_pop = []
for (i, course) in courses.items():
    for (j, other_course) in courses.items():
        if i == j: continue
        if course["title"] == other_course["title"]:
            if other_course["title"] == "": continue
            other_course["title"] = ""
            dupe = False
            for section in course["sections"]:
                if section == other_course["sections"][0]:
                    dupe = True
                    break
            if dupe: continue
            course["sections"] += other_course["sections"]
for i in reversed(list(courses.keys())):
    if courses[i]["title"] == "":
        courses.pop(i)

with open("courses.json", "a") as course_file:
  course_file.write(json.dumps(courses, indent=4))
