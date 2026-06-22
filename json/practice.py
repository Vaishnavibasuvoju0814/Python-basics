# import json
# student = {
#     "Name":"Vaishu",
#     "Rollno":11
# }
# print(student)
# print(type(student)) # gives dict type

# # dumps() python object -> json string
# student = json.dumps(student)
# print(student)
# print(type(student)) # gives  json string type

# # #loads() json string -> python object
# # data = json.loads(student)
# # print(data)
# # print(type(data))

# #dump() writes python object to json file ->student is json string
# with open("student.json","w") as file:
#     json.dump(student,file)
    
# print(file)
#load
import json

with open("student.json", "r") as file:
    data = json.load(file)

print(data)
print(type(data))