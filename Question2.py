class Person:

    def __init__(self,name,age,email):
        self._name=name
        self._age=age
        self._email=email

    def display_info(self):
        print("Name:",self._name)
        print("Age:",self._age)
        print("Email:",self._email)


class Trainee(Person):

    def __init__(self,name,age,email,batch_id,marks,num_projects,num_publications):
        super().__init__(name,age,email)
        self._batch_id=batch_id
        self._marks=marks
        self._num_projects=num_projects
        self._num_publications=num_publications

    def average_marks(self):
        return sum(self._marks)/len(self._marks)

    def display_trainee_info(self):
        self.display_info()
        print("Batch ID:",self._batch_id)
        print("Marks:",self._marks)
        print("Average:",self.average_marks())
        print("Projects:",self._num_projects)
        print("Publications:",self._num_publications)


class SDETTrainee(Trainee):

    def __init__(self,name,age,email,batch_id, marks,num_projects,num_publications,tool_proficiency):

        super().__init__(name,age,email,batch_id,marks,num_projects,num_publications)
        self._tool_proficiency=tool_proficiency

    def compute_aggregate(self):
        avg_marks=self.average_marks()
        aggregate=((avg_marks*0.6)+(self._num_projects*5)+(self._num_publications*3))
        return aggregate

    def display_sd_info(self):
        self.display_trainee_info()
        print("Tool:",self._tool_proficiency)
        print("Aggregate:",self.compute_aggregate())


trainee_list=[]

for i in range(2):

    name=input("Enter the name: ")
    age=int(input("Enter the Age: "))
    email=input("Enter the email: ")
    batch=input("Enter the Batch: ")
    
    marks=[]
    for j in range(5):
        mark=int(input("Enter the marks: "))
        marks.append(mark)

    project=int(input("Enter the no of project: "))
    public=int(input("Enter the no of publication: "))
    tool=input("Enter the Tool: ")

    sdetTrainee=SDETTrainee(name,age,email,batch,marks,project,public,tool)
    trainee_list.append(sdetTrainee)


highest=trainee_list[0]

for trainee in trainee_list:

    trainee.display_sd_info()
    if trainee.compute_aggregate() > highest.compute_aggregate():
        highest=trainee


print("Highest Aggregate Trainee")
print("Name:",highest._name)
print("Aggregate:",highest.compute_aggregate())