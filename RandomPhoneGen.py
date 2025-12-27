import os
os.environ.setdefault('DJANGO_SETTING_MODULE','sunnyjobs.setting')
import django
django.setup()
from random import randint
from faker import Faker
faker = Faker()

def phonenumbergen():
    d1 = randint(6, 9)
    num = str(d1)
    for _ in range(9):
        num += str(randint(0, 9))
    return "+91" + num  # Adding +91 for Indian country code

for _ in range(10):
    print(phonenumbergen())


def populate(n):
    for i in range(n):
        fdate = faker.date()
        fcompany = faker.company()
        ftitle = faker.random_element(elements=('Project Manager'))
        feligibility = faker.random_element(elements=('B.Tech','M.Tech','MCA','BCA'))
        faddress = faker.address()
        fphonenumber = phonenumbergen()
        hyd_jobs_record = HydJobs.objects.get_or_create(
            date = fdate
            company = fcompany
            Title = ftitle
            Eligibility = feligibility
            Address = faddress
            PhoneNumber = fphonenumber
        )