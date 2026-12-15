class ContactValidator:
    def __init__(self,name):
        self.name = name

    def validate_name(self):
        if isinstance(self.name, str) and self.name.strip() != "":
            return True
        else:
            return False
    
obj = ContactValidator("Avishkar")
print(obj.validate_name())

obj1 = ContactValidator(" ")
print(obj1.validate_name())

obj2 = ContactValidator(124421)
print(obj2.validate_name())

obj3 = ContactValidator("Hello World")
print(obj3.validate_name())
