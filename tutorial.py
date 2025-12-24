from pymongo import MongoClient

client = MongoClient("localhost", 27017)

my_db = client["test03"]

#my_db.create_collection("stagiare")

#my_db.stagiare.insert_many(
#    [
#        {"code" : 1, "nom": "habib","ville": "Laayoune", "note": 18},
#        {"code" : 2, "nom": "hamza","ville": "smara", "note": 19},
#        {"code" : 3, "nom": "ahmed","ville": "Laayoune", "note": 14},
#        {"code" : 4, "nom": "mohamed","ville": "Agadir", "note": 8.5}
#    ]
#)


for user in my_db.stagiare.find() : 
    if user["ville"] == "Laayoune" :
        print(user)