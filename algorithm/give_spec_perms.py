from add_student_to_course import add_student_to_course

def give_spec_perms (course : dict, student : dict):
	if not course["id"] in student["spec_perms"]:
		return False
	return add_student_to_course(course, student)

def give_spec_perms_all (courses : dict, students : dict):
	for cid, sid in zip(courses.keys(), students.keys()):
		give_spec_perms(courses[cid], students[sid])