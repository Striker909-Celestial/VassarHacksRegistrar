import random

def check_time_conflict (time_1 : dict, time_2: dict, grace = 10):
	if time_1["day"] != time_2["day"]:
		return False
	st1 = time_1["start"]
	st2 = time_2["start"]
	en1 = time_1["end"]
	en2 = time_2["end"]
	return st1 < st2 < en1 + grace or st2 < st1 < en2 + grace

def check_times_conflict (times_1 : list, times_2 : list, grace = 10):
	return any (check_time_conflict(times_1[i], times_2[j], grace)
		for i in range(len(times_1))
		for j in range(len(times_2)))

def find_compatible_sections (sections : list, student_times : list, grace = 10):
	compatible_sections = []
	for i in range(len(sections)):
		if not check_times_conflict(sections[i], student_times, grace):
			compatible_sections.append(i)
	return compatible_sections

def add_student_to_course (course : dict, student : dict, grace = 10):
	credits = course["credits"]
	points = student["rankings"][course["id"]]
	student["rankings"].pop(course["id"])
	if student["credits"] < credits:
		return False
	for rule in student["rules"]:
		if not course["id"] in rule["courses"]:
			continue
		elif len(list(set(rule["courses"]).union(set(student["courses"])))) >= rule["max_num"]:
			return False
	compatible_sections = find_compatible_sections(course["sections"], student["times"], grace)
	if len(compatible_sections) == 0:
		return False
	section = random.choice(compatible_sections)
	course["students"][section].append(student["id"])
	student["credits"] -= credits
	student["courses"].append(course["id"])
	student["times"].extend(course["sections"][section])
	student["points"] += points
	return True

