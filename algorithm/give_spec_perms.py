from add_student_to_course import add_student_to_course

def give_spec_perms (course : dict, student : dict):
	if not course["id"] in student["spec_perms"]:
		return False
	return add_student_to_course(course, student)

def give_spec_perms_all (courses : list, students : list):
	for course, student in zip(courses, students):
		give_spec_perms(course, student)