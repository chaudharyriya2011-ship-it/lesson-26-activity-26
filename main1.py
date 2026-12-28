class IOSclass:
    def __init__(self):
        self.str1 = ""
    def get_string(self):
        self.str1 = input("Enter a string: ")
    def print_string(self):
        print("The result is: " ,self.str1.upper())
string1 = IOSclass()
string1.get_string()
string1.print_string()