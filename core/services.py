from .models import Job
from .utils import format_job_title

def create_job(data):
    data = data.copy()

    data["title"] = format_job_title(data["title"])
    
    job = Job.objects.create(**data)
    return job