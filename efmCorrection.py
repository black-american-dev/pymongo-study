from pymongo import MongoClient

client = MongoClient("localhost", 27017)
db = client["G_Cours"]

req = db.Cours.find({'titre': 'Développement Web'})

for cours in req :
    count = 0
    for s in cours['stagiaires'] : 
        if s['statut'] == 'inscrit' :
            count =+1

print(count)
#db.Cours.update_one({'titre': 'Data Science'},{'$set': {'stagiaires.$[].statut': 'termine'}})
req2 = db.Cours.find()
print(list(req2))