students=[]
print('welcome to the student organizer!')

for i in range(100):
    print('---select an option---')
    print('1.add student')
    print('2.display all student')
    print('3.update student information')
    print('4.delete student')
    print('5.display subject offered')
    print('6.exit')

choice=input('Enter your choice:')

match choice:
    case '1':
        sid=input('Enter student id:')
        name=input('Enter student name:')
        age=int(input('Enter student age:'))
        grade=input('Enter student grade:')
        dob=input('Enter date of birth(YYYY-MM-DD):')
        sub=input('Enter subjects:')

        info=(sid,dob)
        student={
            'Id':sid,
            'Name':name,
            'Age':age,
            'Grade':grade,
            'Dod':info[1],
            'subjects':sub.split(",")
        }

        students.append(student)
        print('student added successfully..!')
    case '2':
        if len(students)==0:
            print('no student found..!')
        else:
            for student in students:
                print('/nstudent details')
                print('Id:',student['Id'])
                print('Name:',student['Name'])
                print('Age:',student['Age'])
                print('Grade:',student['Grade'])
                print('Dob:',student['Dod'])
                print('subjects:',student['subjects'])
    case '3':
        sid=input('Enter studnet id:')
        found=False
        for student in students:
            if student['Id'] == sid:
                found=True
                age=int(input('Enter new age:'))
                student['Age']=age
                print('student updated successfully..!')
        if found==False:
            print('student not found!')
    case '4':
        sid=input('Enter studnet id:')
        found=False
        for student in students:
            if student['Id']==sid:
                students.remove(student)
                found=True
                print('Studnet deleted successfully..!')
                
        if found==False:
            print('student not found!')
    case '5':
        subjects=set()
        for student in students:
            sub=student['subjects']
            for s in student['subjects']:
                subjects.add(s.strip())
        print('subjects offered:',subjects)
    case '6':
        print('Thank you for using studnet data organizer...!')
    case _:
        print('invalid option')
