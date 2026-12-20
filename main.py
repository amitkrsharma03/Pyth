'''
Creating a employee management system 
Add User
1. Ask the user for employee id
2. Ask for employee name
3. Ask for salary
4. Ask for department
5. Check whether employee id already exist
6. If yes tehn reject the entry
7. Othewrwise add 

View all Employee
1. Display all employee
2. If empty then come back with a message

Search for a specific employee
1. Take ID of employee 
2. Display the specific employee

Average Salary
1. Do the sum of salaries 
2. Divide by the total no. of employees

Delete Employee
1. Delete a specific employee or delete all based on the input
'''
employee = []

def checkIfAlready(id):
    return any(emp['ID'] == id for emp in employee)


def add_emp():
    id = input('ID ? ').strip()
    if not id.isdigit():
        print('ID must be a number')
        return
    if checkIfAlready(id):
        print('ID already exist, Give Unique ID')
        return
    name = input('Name ? ').strip()
    if not name:
        print('Name cant be empty')
        return
    dep = input('Department ? ').strip()

    try:
        sal = float(input('Salary ? ').strip())
    except ValueError:
        print('Salary must be a number')
        return
    
    employee.append({'ID': id, 'Name': name, 'Department': dep, 'Salary': sal})
    print('\nEmployee added successfully:', employee[-1])

      

def view_emp():
     if not employee:
          print('No records, first add \'em up')
          return
     print(f"{'ID':<10}{'Name':<10}{'Department':<15}{'Salary':<10}")
     print("-"*45)
     #le me first sort it 
     for e in sorted(employee, key=lambda e: int(e['ID'])):
      print(f"{e['ID']:<10}{e['Name']:<10}{e['Department']:<15}{e['Salary']:<10.2f}")

     #for e in employee:
      #    print(f"{e['ID']:<10}{e['Name']:<10}{e['Department']:<15}{e['Salary']:<10}")

def search_emp():
     if not employee:
        print('No records, first add \'em up')
        return
     iod = input('Give id to search: ').strip()
     for emp in employee:
         if emp['ID'] == iod:
             print(f"{'ID':<10}{'Name':<10}{'Department':<15}{'Salary':<10}")
             print("-"*45)
             print(f"{emp['ID']:<10}{emp['Name']:<10}{emp['Department']:<15}{emp['Salary']:<10}")
             return
     print(f'No employee found with ID {iod}')

def avg_salary():
     if not employee:
        print('No records, first add \'em up')
        return
     size = len(employee)
     total = sum(e['Salary'] for e in employee)
     print(f"Avg Salary of {size} employees: {total/size:.2f}")
     '''salaries = 0
     for e in employee:
         salaries += float(e['Salary'])
     avg = salaries/size
     print(f"Avg Salary of {size} employees : {avg:.2f}")
        ''' 


def del_emp():
     if not employee:
             print('No records, first add \'em up')
             return
     dele = input('Give id to delete or if want to delete whole enter All: ').strip().lower()
     if dele == 'all':
             confirm = input('Are you sure you want to delete ALL records? (y/n): ').strip().lower()
             if confirm == 'y':
                 employee.clear()
                 print('All records deleted')
             else:
                 print('Cancelled')
                 return

     for e in employee:
          if e['ID'] == dele:
            employee.remove(e)
            print(f'Employee {dele} deleted')
            view_emp()
            return
     
     print('Record not found')
     

def show_menu():
    print('\n-----EMPLOYEE MANAGEMENT SYSTEM---')
    print('1. Add Employee')
    print('2. View all Employee')
    print('3. Search a Employee')
    print('4. Avg Salary')
    print('5. Delete a Employee')
    print('0. Exit')

def main():

   actions = {
           '1' : add_emp,
           '2' : view_emp,
           '3' : search_emp,
           '4' : avg_salary,
           '5' : del_emp
       }

   while True:
           show_menu()
           act = input('Choose an option to task: ').strip()
   
           if act == '0':
               print('Good bye! Bro')
               break
           elif act in actions:
               actions[act]()
           else:
               print('Choose a valid option')

if __name__ == '__main__':
    main()
