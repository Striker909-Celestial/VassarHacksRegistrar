def score_student_schedule (student : dict):
	return student["points"] / student["max_points"]

def score_all_schedules (students : dict):
	return {id : score_student_schedule(student) for id, student in students}

def sort_ids_by_score (scores : dict):
	return [id for _, id in sorted(zip(scores.values(), scores.keys()))]

def schedule_grader (students : dict, target_percentile = 0.25):
	scores = score_all_schedules(students)
	ids = sort_ids_by_score(scores)
	num_to_score = int(len(ids) * target_percentile)
	percentile_total = sum(scores[id] for id in ids[:num_to_score])
	return float(percentile_total) / float(num_to_score)
	