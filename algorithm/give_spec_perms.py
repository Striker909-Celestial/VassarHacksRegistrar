from .add_student_to_course import add_student_to_course

def give_spec_perms_all (courses : dict, students : dict):
	c = []
	s = []
	for id in students:
		student = dict(students[id])
		for cid in student["spec_perms"]:
			add_student_to_course(courses[cid], student)
		students[id] = student
	return dict(courses), dict(students)