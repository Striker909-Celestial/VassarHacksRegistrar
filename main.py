from algorithm.schedule_builder import optimal_schedule_builder
from algorithm.give_spec_perms import give_spec_perms_all
import data.course as course
import data.student as student

courses_ = course.process_course_data(course.fetch_course_data("data/courses.json"))
students_ = student.process_student_data(student.fetch_student_data("data/student_data"), courses_)

print(f"Num Courses: {len(courses_)}")
print(f"Num Students: {len(students_)}")

total_credits_requested = sum(student["credits"] for student in students_.values())
total_courses_ranked = sum(len(student["rankings"]) for student in students_.values())

print(f"Average Credits Requested: {total_credits_requested / len(students_)} per student")
print(f"Average Courses Ranked: {float(total_courses_ranked) / len(students_)} per student")

courses, students = give_spec_perms_all(courses_, students_)
score, best_students, best_courses = optimal_schedule_builder(courses, students, 100)

course.save_course_data(best_courses, "data/best_courses.json")
student.save_student_data(best_students, "data/best_students.json")

num_courses = sum(len(student["courses"]) for student in best_students.values())
print (f"Average Courses Per Student: {float(num_courses) / len(best_students)}")