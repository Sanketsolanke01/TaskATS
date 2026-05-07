def calculate_score(job_skills, candidate_skills):
    job_set = set([skill.strip() for skill in job_skills.lower().split(',') if skill.strip()])
    candidate_set = set([skill.strip() for skill in candidate_skills.lower().split(',') if skill.strip()])

    matched = job_set.intersection(candidate_set)
    score = (len(matched) / len(job_set)) * 100 if job_set else 0
    return round(score, 2)
