# Python Classes and Objects (OOP) — Complete Examples (Day 21)
# Prepared for: Estiak Ahamed Tasin

# ==========================================
# 1. EVERYTHING IN PYTHON IS AN OBJECT
# ==========================================
for item in [10, "string", True, [], (), set(), {}]:
    print(f"{str(item):<10} -> {type(item)}")


# ==========================================
# 2. CLASS, CONSTRUCTOR (__init__), METHODS & DEFAULT VALUES
# ==========================================
class Person:
    def __init__(self, firstname="Asabeneh", lastname="Yetayeh", age=250, country="Finland", city="Helsinki"):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.country = country
        self.city = city
        self.skills = []

    def person_info(self):
        return f"{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}."

    def add_skill(self, skill):
        self.skills.append(skill)


p1 = Person()
print("\n--- Person (Default) ---")
print(p1.person_info())
p1.add_skill("HTML")
p1.add_skill("CSS")
p1.add_skill("JavaScript")
print("Skills:", p1.skills)

p2 = Person("John", "Doe", 30, "Nomanland", "Noman city")
print("\n--- Person (Custom) ---")
print(p2.person_info())
print("Skills:", p2.skills)


# ==========================================
# 3. INHERITANCE & METHOD OVERRIDING (super())
# ==========================================
class Student(Person):
    def __init__(self, firstname="Asabeneh", lastname="Yetayeh", age=250, country="Finland", city="Helsinki", gender="male"):
        self.gender = gender
        super().__init__(firstname, lastname, age, country, city)

    def person_info(self):
        pronoun = "He" if self.gender == "male" else "She"
        return f"{self.firstname} {self.lastname} is {self.age} years old. {pronoun} lives in {self.city}, {self.country}."


print("\n--- Student (Inheritance & Overriding) ---")
s1 = Student("Eyob", "Yetayeh", 30, "Finland", "Helsinki", "male")
s1.add_skill("JavaScript")
s1.add_skill("React")
s1.add_skill("Python")
print(s1.person_info())
print("Skills:", s1.skills)

s2 = Student("Lidiya", "Teklemariam", 28, "Finland", "Espoo", "female")
s2.add_skill("Organizing")
s2.add_skill("Marketing")
s2.add_skill("Digital Marketing")
print("\n" + s2.person_info())
print("Skills:", s2.skills)
