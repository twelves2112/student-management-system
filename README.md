# SEN 201 – Introduction to Software Engineering

Course Code: SEN 201
Course Title: Introduction to Software Engineering
Assignment Title: Student Management System
Student Name: Marvellous Adebayo Olumide
Matric Number:25/17770
Date: 01/01/2026
---

## ASSIGNMENT TITLE

**Student Management System**

---

## 1. INTRODUCTION

### 1.1 Background

Software engineering is the systematic disciplined application of engineering principles to the design, development, testing, deployment and maintenance of software. This assignment demonstrates the application of core Software Engineering principles through the systematic design, development, and implementation of a **Student Management System**, following the Software Development Life Cycle (SDLC).

### 1.2 Project Description

The Student Management System is a Python-based application designed to manage student records efficiently. It allows an administrator to add, view, update, and delete student information such as student ID, name, course, and level.

---

## 2. SOFTWARE DEVELOPMENT LIFE CYCLE (SDLC)

The Software Development Life Cycle (SDLC) is a structured framework that defines the stages involved in developing software from conception to maintenance. The SDLC phases applied to this project are explained below.

---

## 3. REQUIREMENT ANALYSIS PHASE

### 3.1 Stakeholders

* System Administrator

### 3.2 Functional Requirements

* The system shall allow the administrator to add a student record.
* The system shall allow the administrator to view all student records.
* The system shall allow the administrator to update student details.
* The system shall allow the administrator to delete a student record.

### 3.3 Non-Functional Requirements

* The system shall be easy to use.
* The system shall respond quickly.
* The system shall be reliable and accurate.

### 3.4 Output

* Software Requirements Specification (SRS)

---

## 4. DESIGN PHASE

### 4.1 System Architecture

The system adopts a **Layered Architecture**, consisting of:

* Presentation Layer (Command Line Interface)
* Logic Layer (StudentManager class)
* Data Layer (In-memory data storage)

### 4.2 UML Design

#### Use Case Diagram (Description)

* **Actor:** Administrator
* **Use Cases:**

  * Add Student
  * View Students
  * Update Student
  * Delete Student

#### Class Diagram (Description)

**Class: Student**

* Attributes: student_id, name, course, level
* Method: **str**()

**Class: StudentManager**

* Attribute: students
* Methods:

  * add_student()
  * view_students()
  * update_student()
  * delete_student()

---

## 5. DEVELOPMENT (IMPLEMENTATION) PHASE

The system was implemented using Python and Object-Oriented Programming (OOP) principles, ensuring modularity, reusability, and ease of maintenance. The following modules were created:

* **student.py:** Defines the Student class
* **student_manager.py:** Manages student-related operations
* **main.py:** Provides the user interface

All class names, methods, and attributes used during the design phase were strictly maintained during implementation.

---

## 6. TESTING PHASE

### 6.1 Unit Testing

Individual methods such as add_student(), update_student(), and delete_student() were tested separately.

### 6.2 System Testing

The complete system was executed to ensure proper interaction between components.

### 6.3 User Acceptance Testing

Sample student data was used to verify that the system meets user requirements.

---

## 7. DEPLOYMENT PHASE

The application is deployed as a local Python application and executed via the command line. The source code is hosted on GitHub for version control and accessibility.

---

## 8. MAINTENANCE PHASE

The system can be maintained and improved by:

* Adding database support
* Implementing user authentication
* Developing a graphical user interface

---

## 9. CONCLUSION

This project successfully demonstrates the application of Software Engineering principles using the Software Development Life Cycle. The Student Management System fulfills all functional requirements and provides a solid foundation for future enhancements.

---

## 10. GITHUB REPOSITORY

The complete source code for this project is available on GitHub and includes proper documentation and version control.
