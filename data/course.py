# CLASS TIME
# ----------
# "day"   : str
# "start" : int
# "end"   : int

# COURSE DATA
# ------------
# "id"         : str
# "title"      : str
# "instructor" : str
# "dept"       : list str
# "cap"        : int
# "sections"   : list list class_time
# "credits"    : int

# COURSE OUTPUT
# -------------
# "id"         : str
# "title"      : str
# "instructor" : str
# "dept"       : list str
# "prereqs"    : list str
# "cap"        : int
# "sections"   : list list class_time
# "students"   : list list int

import json

def fetch_course_data (path : str):
	with open(path) as f:
		return json.load(f)

def process_course_data (course_data : dict):
	courses = {}
	for course in course_data.values():
		courses[course["id"]] = course
		courses[course["id"]]["students"] = [[] for i in range(len(course["sections"]))]
	return courses

def save_course_data (courses : dict, path : str):
	with open(path, "w") as f:
		f.write(json.dumps(courses, indent=4))