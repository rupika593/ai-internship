AI-INTERNSHIP NOTES
FOUR PILLARS OF OOP CONCEPTS:
OOP is the standard for Object-Oriented Programming. The core concepts of OOP are  
Abstraction, Polymorphism, Encapsulation, Inheritance
 	Abstraction:
•	Hiding the actual logic and focusing on the implementation.
•	An abstract method is used to provide a framework (template, blueprint).
•	We cannot create objects for an abstract method.
•	All abstract methods should be overridden.
•	An abstract class can be inherited.
•	To implement abstract methods, we have to import the ABCMeta abstract method from the abc package.
•	An abstract class is a class that contains both abstract and non-abstract methods.
•	We will define the abstract methods by using @ abstract method 
 	 Polymorphism:
•	Allowing different classes to use the same method name in their own way.
•	Poly->Many, Morphism->forms
•	Ability to take more than one forms.
•	There are two types of polymorphism:
	Compile Time (Method Overloading):
    *Methods having the same name with different arguments.
     Example:
                 def sum(x,y):
                       def sum(x,y,z):
	Run Time (Method Overriding):
         *Method with the same name with the same arguments.
             Example:
                        def sum(x,y):
                        def sum(x,y):
                        def sum(x,y):
 	Encapsulation(security):
•	Variables and methods are binding within a class.
•	By using Access specifiers, we provide security to data.
•	The Access specifiers are private, public, and protected.
•	Public ->x=10(anyone can access)
•	Private->__x=10(within class)
•	Protected->_x=10(within child class) 
•	Note: we have to declare a variable with a private property; we can give read access by using a get method, and we can modify variable values, i.e
write access by using a set method.
 	Inheritance:((Reusability)
•	Sharing data from one class to another class.
•	It is defined as acquiring properties from a parent to a child class.
•	There are five types of inheritance: -

 

 	SOLID is a set of 5 design rules that stop your code from becoming a tangled mess as your project grows.



SOLID Principles in Object-Oriented Programming
SOLID is a set of 5 object-oriented design rules that keep code clean, flexible, and easy to maintain as a project grows.
________________________________________
1. S — Single Responsibility Principle (SRP)
•	Definition: A class should have only one job or one reason to change.
•	Example: Instead of putting book data, database saving, and receipt printing inside a single Book class, split them into three separate classes: Book (stores details), Book Repository (saves data), and Receipt Printer (prints receipts).
2. O — Open/Closed Principle (OCP)
•	Definition: Software entities (classes, modules, functions) should be open for extension, but closed for modification.
•	Example: Instead of editing a giant if/elif block inside calculate fine() every time a new item type is added, create a base Library Item class and extend it with separate Book, Magazine, and DVD child classes that each calculate their own fine.
3. L — Leskov Substitution Principle (LSP)
•	Definition: Subclasses (child classes) must be able to replace their base classes (parent classes) without breaking the application.
•	Example: If a Book parent class has a borrow () method, a Reference Book child class should not inherit from it and crash when borrow () is called. Instead, only place borrow () in a Borrowable Item parent class.
4. I — Interface Segregation Principle (ISP)
•	Definition: Clients should not be forced to depend on interfaces or methods they do not use.
•	Example: Instead of one large Library User interface forcing regular members to implement add_new_book (), split it into smaller, specific interfaces like Borrowable (for members) and CatalogManageable (for librarians).
5. D — Dependency Inversion Principle (DIP)
•	Definition: High-level modules should not depend on low-level modules; both should depend on abstractions.
•	Example: A Library class should not be hard-coded to save data only to a local text file. Instead, it should depend on a general Storage interface so you can easily switch between a text file and a database without rewriting the Library class.
________________________________________
Quick Summary
•	S (Single Responsibility): One class = One job.
•	O (Open/Closed): Add new features via new code, not by rewriting old code.
•	L (Liskov Substitution): Child classes must honour parent class behaviour.
•	I (Interface Segregation): Prefer many small, specific interfaces over one giant interface.
•	D (Dependency Inversion): Depend on general abstractions, not specific low-level details.
         
15 common questions asked in interviews on OOP concepts:
    15 Common OOP Interview Questions & Answers
1. What is the difference between a Class and an Object?
A Class is a logical blueprint or template that defines the variables and methods a certain type of entity will have without occupying memory.
An Object is a real-world instance created from that class blueprint that occupies actual memory space.
For example, Car is a class defining general properties, while your specific red car parked outside is an object.
2. What are the four main pillars of Object-Oriented Programming?
The four pillars of OOP are Encapsulation, Abstraction, Inheritance, and Polymorphism.
Encapsulation bundles and protects data, while Abstraction hides complex background details from the user.
Inheritance allows code reuse across parent-child classes, and Polymorphism lets different objects respond uniquely to the same method name.
3. What is Encapsulation, and how is it implemented in Python?
Encapsulation is the practice of wrapping data (attributes) and methods into a single class while restricting direct external access to protect data.
In Python, it is implemented using a single underscore (_var) for protected attributes or double underscores (__var) for private name mangling.
External code must then safely read or update that data through public getter and setter methods.
4. What is the difference between Abstraction and Encapsulation?
Encapsulation focuses on data security by hiding internal variables inside a class so outside code cannot accidentally corrupt them.
Abstraction focuses on hiding complexity at the design level by showing only essential controls while concealing messy background logic.
Driving a car with a brake pedal is abstraction, while sealing the engine components under the hood is encapsulation.
5. What is Inheritance, and what are its main types?
Inheritance allows a child class to acquire attributes and methods from an existing parent class to promote code reusability.
Python supports five types: Single (one parent, one child), Multilevel (chain of inheritance), and Multiple (multiple parents, one child).
It also includes Hierarchical (one parent, multiple children) and Hybrid (a combination of two or more types).
6. What is Polymorphism, and how do Method Overriding and Overloading differ?
Polymorphism allows a single method name to work differently across multiple classes.
Method overriding happens when a child class redefines a method inherited from its parent class to change its behaviour.
Method Overloading uses one method name with different parameters, which Python mimics using default arguments (def add(a, b=0):).
7. What is the __init__ method in Python, and why is it important?
The __init__ method is a special constructor method in Python classes that runs automatically whenever a new object is created.
Its main job is to initialise the newly created object's instance attributes with starting values.
This guarantees that every object starts with valid required data without needing manual variable assignments afterwards.
8. What does the self-keyword represent in Python classes?
In Python, self represents the specific object instance that is currently calling a method.
When multiple objects exist, self helps Python know which object's data to read or update using self-attribute.
Passing self as the first parameter of instance methods is a universal Python standard for clarity.
9. What is the purpose of the super () function in Python?
The super () function returns a proxy object of the parent class so you can call its methods inside a child class.
It is most commonly used as super (). __init__ () to run the parent constructor without rewriting setup code.
Using super () avoids hardcoding the parent class name, making future code updates much easier.
10. What is the difference between a Class Variable and an Instance Variable?
An Instance Variable (self.name) belongs exclusively to one specific object and does not affect other objects when changed.
A Class Variable is defined inside the class body outside any method, and one shared copy is used by all instances.
Use instance variables for unique object data like book_title, and class variables for shared counters like total_books.
11. What is the difference between @classmethod and @staticmethod?
A @classmethod takes cls as its first parameter, allowing it to read or modify shared class-level state.
A @staticmethod takes no automatic self or cls argument and works like a regular utility function grouped inside a class.
Use @classmethod for alternative constructors and @staticmethod for independent helper calculations.
12. What is the Diamond Problem in Multiple Inheritance, and how does Python solve it?
The Diamond Problem happens when Class D inherits from both B and C, which both inherit from a shared parent Class A.
If B and C override a method from A, ambiguity arises over which version Class D should inherit.
Python solves this automatically using MRO (Method Resolution Order), searching left-to-right (D -> B -> C -> A).
13. What is the difference between Composition and Inheritance?
Inheritance models an "is-a" relationship, where a child class is a specialised version of a parent (Car is a Vehicle).
Composition models a "has-a" relationship, where one class contains objects of other classes (Library has Books).
Developers often prefer composition over deep inheritance because it keeps classes flexible and easy to test.
14. What is an Abstract Class, and how do you create one in Python?
An Abstract Class is an incomplete blueprint that cannot be instantiated directly and exists only to be inherited by child classes.
It uses abstract methods to enforce a strict rule that every child class must implement those specific methods.
In Python, you create one by inheriting from ABC and decorating methods with @abstractmethod from the abc module.
15. What are Magic (Dunder) Methods in Python, and why are they useful?
Magic (Dunder) methods are predefined methods surrounded by double underscores, such as __init__, __str__, and __len__.
Python calls them automatically behind the scenes when you use built-in functions or operators on custom objects.
Implementing them lets your custom classes work naturally with standard tools like print(), len(), and ==.

                            

    
 


