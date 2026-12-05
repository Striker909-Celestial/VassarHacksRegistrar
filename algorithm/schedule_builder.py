import random
from tqdm import tqdm
from .add_student_to_course import add_student_to_course
from .schedule_grader import schedule_grader, score_student_schedule

def find_student_with_highest_ranking (course_id, student_ids : list, students: dict):
	m = 0
	id = -1
	for student_id in student_ids:
		student = students[student_id]
		if course_id in student["rankings"]:
			ranking = (student["rankings"][course_id] + 1) * (1 - score_student_schedule(student))
			if ranking >= m:
				m = ranking
				id = student_id
	return id

def check_student_full (student_id, students : dict):
	return students[student_id]["credits"] == 0

def check_course_full (course_id, courses : dict):
	for i in range(len(courses[course_id]["students"])):
		if len(courses[course_id]["students"][i]) != courses[course_id]["cap"]:
			return False
	return True

def check_all_students (student_ids : list, students : dict):
	rem = []
	for student_id in student_ids:
		if check_student_full(student_id, students):
			rem.append(student_id)
	for student_id in rem:
		student_ids.remove(student_id)

def check_all_courses (course_ids : list, courses : dict):
	rem = []
	for course_id in course_ids:
		if check_course_full(course_id, courses):
			rem.append(course_id)
	for course_id in rem:
		course_ids.remove(course_id)

def schedule_builder (courses : dict, students : dict):
	student_ids = list(students.keys())
	course_ids = list(courses.keys())
	while len(student_ids) > 0 and len(course_ids) > 0:
		start_size_students = len(student_ids)
		start_size_courses = len(course_ids)
		for course_id in course_ids:
			student_id = find_student_with_highest_ranking(course_id, student_ids, students)
			if student_id == -1: continue
			add_student_to_course(courses[course_id], students[student_id])
		if len(student_ids) == start_size_students and len(course_ids) == start_size_courses:
			break
		check_all_students(student_ids, students)
		check_all_courses(course_ids, courses)
		random.shuffle(student_ids)

def optimal_schedule_builder (courses : dict, students : dict, ites, target_graded_percentile=0.25):
	best_grade = 0.0
	best_student_schedule = None
	best_course_schedule = None
	for _ in tqdm(range(ites)):
		courses_copy = dict(courses)
		students_copy = dict(students)
		schedule_builder(courses_copy, students_copy)
		grade = schedule_grader(students_copy, target_graded_percentile)
		if grade > best_grade:
			best_grade = grade
			best_student_schedule = students_copy
			best_course_schedule = courses_copy
	return best_grade, best_student_schedule, best_course_schedule