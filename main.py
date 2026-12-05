from algorithm.schedule_builder import optimal_schedule_builder
from algorithm.give_spec_perms import give_spec_perms_all
import data.course as course
import data.student as student

courses_ = course.process_course_data(course.fetch_course_data("data/courses.json"))
students_ = student.process_student_data(student.fetch_student_data("data/student_data"), courses_)
save_rankings = {id : students_[id]["rankings"].copy() for id in students_}

print(f"Num Courses: {len(courses_)}")
print(f"Num Students: {len(students_)}")

total_credits_requested = sum(student["credits"] for student in students_.values())
total_courses_ranked = sum(len(student["rankings"]) for student in students_.values())

print(f"Average Credits Requested: {total_credits_requested / len(students_)} per student")
print(f"Average Courses Ranked: {float(total_courses_ranked) / len(students_)} per student")

courses, students = give_spec_perms_all(courses_, students_)
score, best_students, best_courses = optimal_schedule_builder(courses, students, 10)

course.save_course_data(best_courses, "data/best_courses.json")
student.save_student_data(best_students, "data/best_students.json")

num_courses = sum(len(student["courses"]) for student in best_students.values())
print (f"Average Courses Per Student: {float(num_courses) / len(best_students)}")

s = ""
while s != "q":
	s = input("Enter a student ID to see their schedule: ")
	student = best_students[s]
	print("\nINFORMATION\n--------------------------------------------------------------------------------")
	print(f"  NAME  : {student["name"]}")
	print(f"  YEAR  : {student["year"]}")
	print(f"  ID    : {s}")
	if len(student["major"]) > 0: print(f"  MAJOR : {", ".join(student["major"])}")
	else: print("  MAJOR : UNDECLARED")
	if len(student["corr"]) > 0: print(f"  CORR. : {", ".join(student["corr"])}")
	print("\nRANKINGS\n--------------------------------------------------------------------------------")
	for pts, course in sorted(zip(save_rankings[s].values(), save_rankings[s].keys()))[::-1]:
		title = best_courses[course]["title"]
		print(f"  {title}{" " * (35 - len(title))}: {pts}")
	print("\nCOURSES\n--------------------------------------------------------------------------------")
	for course in student["courses"]:
		title = best_courses[course]["title"]
		print(f"  {title}")
	print("\n--------------------------------------------------------------------------------\n")