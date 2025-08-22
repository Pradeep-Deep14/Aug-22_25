class MyClass:
    def __init__(self,num):
        self.num = num
    
    def instance_method(self):  # no double underscore
        self.num = 30
        return f"{self.num}"

obj = MyClass(10)
obj.instance_method()
print(obj.num)  # Prints 30
