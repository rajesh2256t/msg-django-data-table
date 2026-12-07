from django.core.management.base import BaseCommand
from employees.models import Employee
common_names = [
    "John", "Jane", "Michael", "Emily", "David", "Sarah", "James", "Lisa", "Robert", "Jessica",
    "William", "Amanda", "Joseph", "Ashley", "Daniel", "Jennifer", "Matthew", "Stephanie", "Andrew", "Nicole",
    "Christopher", "Megan", "Joshua", "Lauren", "Ryan", "Rachel", "Brandon", "Amber", "Justin", "Brittany", "Anthony", "Heather", "Kevin", "Melissa", "Brian", "Michelle",
    "Eric", "Kimberly", "Steven", "Elizabeth", "Thomas", "Amber", "Timothy", "Rebecca", "Mark", "Katherine", "Jason", "Victoria", "Jeffrey", "Christina", "Charles", "Danielle",
    "Scott", "Courtney", "Benjamin", "Tiffany", "Adam", "Alexandra", "Patrick", "Samantha", "Sean", "Olivia", "Nathan", "Hannah", "Aaron", "Alyssa", "Zachary", "Kaitlyn",
    "Kyle", "Haley", "Jeremy", "Madison", "Dylan", "Sydney", "Cameron", "Avery", "Jordan", "Taylor", "Morgan", "Bailey", "Peyton", "Riley", "Skylar"
]
roles = [
    "Software Engineer", "Data Analyst", "Project Manager", "UX Designer", "Marketing Specialist", "Sales Representative", "Customer Support", "Business Analyst", "HR Manager", "Financial Analyst",
    "Operations Manager", "Content Writer", "Graphic Designer", "Product Manager", "Quality Assurance Engineer", "IT Support Specialist", "Digital Marketing Manager", "Social Media Coordinator", "Accountant", "Research Scientist",
    "Web Developer", "Database Administrator", "Network Engineer", "Systems Analyst", "Technical Writer", "Event Planner", "Public Relations Specialist", "Recruiter", "Training and Development Specialist", "Logistics Coordinator", "Supply Chain Analyst", "E-commerce Manager", "SEO Specialist", "Mobile App Developer",
    "Cloud Solutions Architect", "Cybersecurity Analyst", "Business Development Manager", "Operations Research Analyst", "Data Scientist", "Machine Learning Engineer", "Artificial Intelligence Specialist", "Blockchain Developer", "Robotics Engineer", "Game Developer", "Virtual Reality Developer", "Augmented Reality Developer",
    "DevOps Engineer", "Embedded Systems Engineer", "Network Security Specialist", "IT Project Manager", "IT Consultant", "IT Auditor", "IT Trainer", "IT Support Technician", "IT Help Desk Analyst", "IT Operations Manager", "IT Service Manager", "IT Infrastructure Engineer", "IT Systems Administrator", "IT Network Administrator",
    "IT Security Analyst", "IT Compliance Officer", "IT Risk Manager", "IT Governance Specialist", "IT Business Analyst", "IT Solutions Architect", "IT Application Developer", "IT Database Developer", "IT Web Developer", "IT Mobile App Developer", "IT Cloud Engineer", "IT DevOps Engineer", "IT Systems Engineer", "IT Network Engineer"
]
departments = [
    "Engineering", "Marketing", "Sales", "Human Resources", "Finance", "Operations", "Customer Support", "Product Management", "Design", "IT", "Legal", "Research and Development",
    "Business Development", "Quality Assurance", "Supply Chain Management", "Public Relations", "Training and Development", "Event Planning", "Data Science", "Artificial Intelligence",
    "Machine Learning", "Blockchain Technology", "Cybersecurity", "Cloud Computing", "Mobile App Development", "Web Development", "Game Development", "Virtual Reality",
    "Augmented Reality", "DevOps Engineering"
]
joined_on_dates = [
    "2020-01-15", "2020-02-20", "2020-03-10", "2020-04-05", "2020-05-12", "2020-06-18", "2020-07-22", "2020-08-30", "2020-09-14", "2020-10-25",
    "2020-11-08", "2020-12-19", "2021-01-03", "2021-02-17", "2021-03-29", "2021-04-11", "2021-05-23", "2021-06-07", "2021-07-19", "2021-08-31",
    "2021-09-15", "2021-10-28", "2021-11-12", "2021-12-24", "2022-01-09", "2022-02-21", "2022-03-05", "2022-04-18", "2022-05-30", "2022-06-14",
    "2022-07-27", "2022-08-10", "2022-09-22", "2022-10-06", "2022-11-19", "2022-12-31", "2023-01-15", "2023-02-28", "2023-03-12", "2023-04-25",
    "2023-05-08", "2023-06-20", "2023-07-03", "2023-08-16", "2023-09-29", "2023-10-12", "2023-11-25", "2023-12-08", "2024-01-21", "2024-02-04", "2024-03-17", "2024-04-30",
]
salaries = [
    50000.00, 60000.00, 70000.00, 80000.00, 90000.00, 100000.00, 110000.00, 120000.00, 130000.00, 140000.00,
    150000.00, 160000.00, 170000.00, 180000.00, 190000.00, 200000.00, 210000.00, 220000.00, 230000.00, 240000.00,
    250000.00, 260000.00, 270000.00, 280000.00, 290000.00, 300000.00, 310000.00, 320000.00, 330000.00, 340000.00,
    350000.00, 360000.00, 370000.00, 380000.00, 390000.00, 400000.00, 410000.00, 420000.00, 430000.00, 440000.00,
    450000.00, 460000.00, 470000.00, 480000.00, 490000.00, 500000.00, 510000.00, 520000.00, 530000.00, 540000.00, 550000.00,
]

class Command(BaseCommand):
    help = 'Seed the database with demo employee data'

    def handle(self, *args, **kwargs):
        for i in range(300):
            name = common_names[i % len(common_names)]
            email = f"{name.lower()}{i}@company.com"
            role = roles[i % len(roles)]
            joined_on = joined_on_dates[i % len(joined_on_dates)]
            salary = salaries[i % len(salaries)]
            department = departments[i % len(departments)]
            Employee.objects.create(name=name, email=email, role=role, joined_on=joined_on, salary=salary, department=department)