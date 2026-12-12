class breaded_chicken:
    def __init__(self,ingredients,time):
        self.time= time
        self.ingredients= ingredients
class drumsticks(breaded_chicken):
    def __init__(self,ingredients,time,spice_level):
        breaded_chicken.__init__(self,ingredients,time)
        self.spice_level = spice_level
d = drumsticks("breadcrumbs","45min","hot")
print("How spicy do you like your breaded chicken?",d.spice_level)
print("What is one ingredient?",d.ingredients)