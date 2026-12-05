from algorithm.schedule_builder import optimal_schedule_builder
from algorithm.give_spec_perms import give_spec_perms_all
import data.course as course
import data.student as student

courses = course.process_course_data(course.fetch_course_data("data/courses.json"))
students = student.process_student_data(student.fetch_student_data("data/students.json"), courses)

give_spec_perms_all(courses.values(), students.values())

score, best_courses, best_students = optimal_schedule_builder(courses, students, 100)
print(score)
course.save_course_data(best_courses, "data/best_courses.json")
student.save_student_data(best_students, "data/best_students.json")