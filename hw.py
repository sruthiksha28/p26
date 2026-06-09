class Dog:
    animal = "dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

dog1 = Dog("Labrador", "Golden")
dog2 = Dog("German Shepherd", "Black and Tan")

print("dog1 is a {}".format(dog1.animal))
print("dog2 is a {}".format(dog2.animal))

print("{} is {}".format(dog1.breed, dog1.colour))
print("{} is {}".format(dog2.breed, dog2.colour))
