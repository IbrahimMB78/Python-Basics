names= ["moiz","sakina","ibrahim","mehlam"]
names.append("Mithu")
names.remove("ibrahim")
print(len(names))
print (names)
for name in names:
    print(f"I like {name}")
movies =["Interstellar","Spider-Man","Avengers","Inception"]
movies.append("Batman")
movies.remove("Avengers")        
for index, movie in enumerate(movies ,1):
    print(f"{index}. {movie}")    
if "Interstellar" in movies:
    print("Great movie!")
numbers= [5,8,0,2,1,7,4,9,6,3]
numbers.sort()
print(numbers)