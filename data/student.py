# RULE
# ----
# "courses" : list str
# "max_num" : int

# STUDENT DATA
# ------------
# "id"         : int
# "name"       : str
# "year"       : int
# "major"      : list str
# "corr"       : list str
# "credits"    : int
# "spec_perms" : list str
# "rankings"   : dict str int
# "rules"      : list rule
# "prereqs"    : list str

# STUDENT OUTPUT
# --------------
# "id"         : int
# "name"       : str
# "year"       : int
# "major"      : list str
# "corr"       : list str
# "credits"    : int
# "spec_perms" : list str
# "rankings"   : list { "course" : str, "pts" : int }
# "rules"      : list rule
# "prereqs"    : list str
# "courses"    : list str
# "times"      : list class_time
# "max_points" : int
# "points"     : int

import json

def fetch_student_data (path : str):
	with open(path) as f:
		return json.load(f)

def process_student_data (student_data : dict, courses : dict, major_bonus = 2, corr_bonus = 1):
	students = {}
	for student in student_data:
		students[student["id"]] = student
		rankings = {}
		max_points = 0
		for course in student["rankings"]:
			ranking = student["rankings"][course]
			if any (dept in student["major"] for dept in courses[course]["dept"]):
				ranking += major_bonus
			elif any (dept in student["corr"] for dept in courses[course]["dept"]):
				ranking += corr_bonus
			rankings[course] = ranking
			max_points += ranking
		students[student["id"]].put("rankings", rankings)
		students[student["id"]].put("max_points", max_points)
		students[student["id"]].put("points", 0)
	return students

def save_student_data (students : dict, path : str):
	with open(path, "w") as f:
		f.write(json.dumps(students, indent=4))