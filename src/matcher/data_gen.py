import random as ra
import datetime as dt

cities = [ "Mansoura","Cairo","Alexandria","Giza","Tanta","Aswan","Luxor","Ismailia","Port Said","Faiyum","Zagazig", "Suez"]
skills = [
    "Python", "python ", "PYTHON",
    "C#", "C++", "Java", "JavaScript",
    "Node.js", "NodeJS", "node.js",
    "SQL", "MySQL", "PostgreSQL",
    "FastAPI", "fastapi", "Django", "Flask",
    "Machine Learning", "ML", "machine learning",
    "Deep Learning", "DL", "deep learning",
    "TensorFlow", "Keras", "PyTorch",
    "OpenCV", "Computer Vision", "CV",
    "NLP", "Natural Language Processing",
    "RAG", "rag", "LangChain",
    "Docker", "Git", "GitHub",
    "HTML", "CSS", "React",
    "Excel", "Power BI", "Pandas", "NumPy",
    "Scikit-learn", "Matplotlib"
]
job_titles = [ "Junior Python Developer","Senior Python Developer","Backend Developer","Frontend Developer","Full Stack Developer",
    "Machine Learning Engineer","Junior Machine Learning Engineer","AI Engineer",
    "Deep Learning Engineer","Computer Vision Engineer","NLP Engineer",
    "Data Analyst","Data Engineer","Software Engineer","Python API Developer",
    "Junior Backend Developer","MLOps Engineer","AI Research Assistant","Business Intelligence Analyst",
    "Software Tester"
]
resume_templates = [
    "Fresh graduate from {city} interested in {skill}.",
    "Junior developer with {years_exp} years of experience in {skill}.",
    "Software engineer skilled in {skill} and {skill2}.",
    "Looking for an opportunity in {skill}.",
    "Experienced professional from {city} with knowledge of {skill}.",
    "AI enthusiast interested in Machine Learning and {skill}.",
    "Backend developer with experience in {skill} and {skill2}.",
    "Recent graduate with basic knowledge of {skill}.",
    "Computer science graduate interested in software development.",
    "Developer with {years_exp} years of experience."
]

start_date = dt.datetime(2026, 6, 1)
end_date = dt.datetime(2026, 12, 1)


def gen_candidate(rng):
    candidates=[]
    for i in range(300):
        raw_skills = rng.sample(skills, rng.randrange(0, 6))
        candidate = {
            "candidate_id": i,
            "city": rng.choice(cities),
            "years_exp": rng.randrange(12),
            "raw_skills":raw_skills,
        }
        template = rng.choice(resume_templates)
 
        # Handle available skills
        if len(raw_skills) >= 2:
            candidate["resume_text"] = template.format(
                city=candidate["city"],
                skill=raw_skills[0],
                skill2=raw_skills[1],
                years_exp=candidate["years_exp"]
            )

        elif len(raw_skills) == 1:
            candidate["resume_text"] = (
                "Fresh graduate interested in " + raw_skills[0]
            )

        else:
            candidate["resume_text"] = (
                "Computer science graduate interested in software development."
            )

        candidates.append(candidate)
    return candidates

def gen_job(rng):
    jobs=[]
    for i in range(60):
        total_days = (end_date - start_date).days
        job_postings={
            "job_id": i,
            "title":rng.choice(job_titles),
            "required_skills":rng.sample(skills,rng.randrange(1,len(skills))),
            "preferred_skills":rng.sample(skills,rng.randrange(1,len(skills))),
            "created_at":start_date + dt.timedelta(days=rng.randrange(total_days + 1)) }
        jobs.append(job_postings)
    return jobs


def gen_appl(rng, candidates, jobs):
    apply = []
    for i in range(1200):
        candidate = rng.choice(candidates)
        job = rng.choice(jobs)

        job_date = job["created_at"]
        available_days = (end_date - job_date).days

        applied_date = job_date + dt.timedelta( days=rng.randrange(available_days + 1))
        application = {
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied_date,
            "shortlisted": rng.choice([0, 1])
        }
        apply.append(application)
    return apply

def generate_dataset(seed=42):
    rng = ra.Random(seed)

    candidates = gen_candidate(rng)
    jobs = gen_job(rng)
    applications = gen_appl(rng, candidates, jobs)
    return candidates, jobs, applications



candidates, jobs, applications = generate_dataset(seed=42)

print("Candidates:", len(candidates))
print("Jobs:", len(jobs))
print("Applications:", len(applications))

