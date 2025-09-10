import sqlite3
from datetime import datetime

connect=sqlite3.connect("Emp.db")
cursor=connect.cursor()

class employee:
    def __init__(self,id,name,doj,sal):
        self._id=id
        self._name=name
        self._doj=doj
        self._sal=sal
    def call_year(self):
        doj_date=datetime.strptime(self._doj,"%Y-%m-%d")
        today=datetime.today()
        year=(today-doj_date).days//365
        return year
    def call_sal(self):
        exp=self.call_year()
        after_hike=self._sal

        if exp>3:
            after_hike+=self._sal*0.5
        elif exp<2:
            after_hike+=self._sal*0.1
        elif exp<1:
            after_hike+=5000
        return after_hike            

Eid=int(input("Enter the Id : "))
Ename=input("Enter the Name of the Employee :")
Edoj=input("Enter the date of join y-m-d : ")
Esal=int(input("Enter the Salary : "))

employee=[
    employee(Eid,Ename,Edoj,Esal)
]

# cursor.execute("create table Employee_data(Eid interger primary key,Ename varchar(20) not null,EDoj date not null,ESalary real,after_hike real)")
for i in employee:
    after_sal=i.call_sal()
    cursor.execute("insert into Employee_data(Eid,Ename,EDoj,ESalary,after_hike)values(?,?,?,?,?)",(i._id,i._name,i._doj,i._sal,after_sal))
    connect.commit()