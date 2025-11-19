from django.db import models

class Vacancy(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(null=True, blank=True)
    salary = models.CharField(max_length=50)
    company_name = models.CharField(max_length=50)
    WORK_FORMAT = (
        ("NOT", "not set"),
        ("PART", "part time"),
        ("FULL", "full time"),
        ("FREELANCE", "freelancer")
    )
    work_type = models.CharField(max_length=10, choices=WORK_FORMAT, null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title


class PhoneCountryCode(models.Model):
    country = models.CharField(max_length=100)
    code = models.CharField(max_length=4)


class Applications(models.Model):
    fullname = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=13)
    cv = models.FileField(upload_to="resumes", null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.fullname
    
    
    
    
