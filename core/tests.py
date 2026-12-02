
from django.test import TestCase

from .models import Job
from .services import create_job
from .utils import format_job_title


class JobUtilsTest(TestCase):

    def test_format_job_title(self):
        result = format_job_title("  python backend developer  ")

        self.assertEqual(result, "Python Backend Developer")


class JobServiceTest(TestCase):

    def test_create_job(self):
        data = {
            "title": "django developer",
            "description": "Develop Django applications"
        }

        job = create_job(data)

        self.assertEqual(job.title, "Django Developer")
        self.assertEqual(job.description, "Develop Django applications")

        self.assertEqual(Job.objects.count(), 1)
