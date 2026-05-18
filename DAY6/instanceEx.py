#for every objecta separate copy of instance variable is created but in case of static variable only one copy is created and  it is accessible for every object of the class
class College:
    collegename="RBU"
    def __init__(self):
        self.studentname="Shweta" 
principal=College()
teacher=College()
accountant=College()
print("principal=",principal.collegename,"......",principal.studentname)
print("teacher=",teacher.collegename,"......",teacher.studentname)
print("accountant=",accountant.collegename,"......",accountant.studentname)
College.collegename="RBU-2024"
principal.studentname="Shweta-2024"
print("principal=",principal.collegename,"|",principal.studentname)
print("teacher=",teacher.collegename,"|",teacher.studentname)
print("accountant=",accountant.collegename,"|",accountant.studentname)