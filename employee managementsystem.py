#include <iostream>
#include <vector>
#include <string>

using namespace std;

struct Employee {
    int id;
    string name;
    int age;
    string department;
    double salary;
};

vector<Employee> employees;

// Add Employee
void addEmployee() {
    Employee emp;

    cout << "\nEnter Employee ID: ";
    cin >> emp.id;

    cin.ignore();

    cout << "Enter Name: ";
    getline(cin, emp.name);

    cout << "Enter Age: ";
    cin >> emp.age;

    cin.ignore();

    cout << "Enter Department: ";
    getline(cin, emp.department);

    cout << "Enter Salary: ";
    cin >> emp.salary;

    employees.push_back(emp);

    cout << "\nEmployee Added Successfully!\n";
}

// Display Employees
void displayEmployees() {
    if (employees.empty()) {
        cout << "\nNo Employee Records Found.\n";
        return;
    }

    cout << "\n------ Employee List ------\n";

    for (const auto &emp : employees) {
        cout << "\nID: " << emp.id;
        cout << "\nName: " << emp.name;
        cout << "\nAge: " << emp.age;
        cout << "\nDepartment: " << emp.department;
        cout << "\nSalary: " << emp.salary;
        cout << "\n--------------------------";
    }
}

// Search Employee
void searchEmployee() {
    int id;
    cout << "\nEnter Employee ID to Search: ";
    cin >> id;

    for (const auto &emp : employees) {
        if (emp.id == id) {
            cout << "\nEmployee Found!\n";
            cout << "ID: " << emp.id << endl;
            cout << "Name: " << emp.name << endl;
            cout << "Age: " << emp.age << endl;
            cout << "Department: " << emp.department << endl;
            cout << "Salary: " << emp.salary << endl;
            return;
        }
    }

    cout << "\nEmployee Not Found.\n";
}

// Update Employee
void updateEmployee() {
    int id;
    cout << "\nEnter Employee ID to Update: ";
    cin >> id;

    for (auto &emp : employees) {
        if (emp.id == id) {

            cin.ignore();

            cout << "Enter New Name: ";
            getline(cin, emp.name);

            cout << "Enter New Age: ";
            cin >> emp.age;

            cin.ignore();

            cout << "Enter New Department: ";
            getline(cin, emp.department);

            cout << "Enter New Salary: ";
            cin >> emp.salary;

            cout << "\nEmployee Updated Successfully!\n";
            return;
        }
    }

    cout << "\nEmployee Not Found.\n";
}

// Delete Employee
void deleteEmployee() {
    int id;
    cout << "\nEnter Employee ID to Delete: ";
    cin >> id;

    for (auto it = employees.begin(); it != employees.end(); ++it) {
        if (it->id == id) {
            employees.erase(it);
            cout << "\nEmployee Deleted Successfully!\n";
            return;
        }
    }

    cout << "\nEmployee Not Found.\n";
}

int main() {

    int choice;

    do {
        cout << "\n====================================";
        cout << "\n   EMPLOYEE MANAGEMENT SYSTEM";
        cout << "\n====================================";
        cout << "\n1. Add Employee";
        cout << "\n2. Display Employees";
        cout << "\n3. Search Employee";
        cout << "\n4. Update Employee";
        cout << "\n5. Delete Employee";
        cout << "\n6. Exit";
        cout << "\nEnter your choice: ";
        cin >> choice;

        switch (choice) {
            case 1:
                addEmployee();
                break;

            case 2:
                displayEmployees();
                break;

            case 3:
                searchEmployee();
                break;

            case 4:
                updateEmployee();
                break;

            case 5:
                deleteEmployee();
                break;

            case 6:
                cout << "\nThank You!\n";
                break;

            default:
                cout << "\nInvalid Choice!\n";
        }

    } while (choice != 6);

    return 0;
}