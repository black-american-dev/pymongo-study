#This Exercice is from <--- exercice1FromWhat.txt --->


from pymongo import MongoClient
clt=MongoClient()
db=clt["dev201"]
#myCol = db["livres"]
#db.create_collection("livres")
#myCol.drop()
#db.livres.insert_many([
#  {
#    "titre": "La trilogie du Caire",
#    "auteur": "Naguib Mahfouz",
#    "genre": "Roman",
#    "prix": 20.0,
#    "annee_publication": 1956,
#    "note": 4.7
#  },
#  {
#    "titre": "Les Échelles du Levant",
#    "auteur": "Amin Maalouf",
#    "genre": "Historique",
#    "prix": 18.5,
#    "annee_publication": 1996,
#    "note": 4.8
#  },
#  {
#    "titre": "Le Saison des épines",
#    "auteur": "Tayeb Salih",
#    "genre": "Roman",
#    "prix": 25.0,
#    "annee_publication": 1966,
#    "note": 4.5
#  },
#  {
#    "titre": "Le Monde du Sourire",
#    "auteur": "Hanan al-Shaykh",
#    "genre": "Littérature féminine",
#    "prix": 25.0,
#    "annee_publication": 2000,
#    "note": 4.3
#  },
#  {
#    "titre": "Le Prophète",
#    "auteur": "Khalil Gibran",
#    "genre": "Philosophique",
#    "prix": 25.0,
#    "annee_publication": 1923,
#    "note": 4.9
#  },
#  {
#    "titre": "La Quête d'Agustina",
#    "auteur": "Naguib Mahfouz",
#    "genre": "Roman",
#    "prix": 18.0,
#    "annee_publication": 1983,
#    "note": 4.6
#  },
#  {
#    "titre": "L'Amour et l'Audace",
#    "auteur": "Hanan al-Shaykh",
#    "genre": "Littérature féminine",
#    "prix": 17.0,
#    "annee_publication": 2005,
#    "note": 4.4
#  }
#])


#req = db.livres.find() 
#for livre in req :
#    if livre["prix"] == 25.0 :
#        print(livre)


# other way to be the prix dynamic :
#reqByVille = db.livres.find_one({'titre' : 'Le Monde du Sourire' },
#                                {'_id': 0 , 'prix': 1})
#prix = reqByVille["prix"]
#req = db.livre.find()
#for livre in req :
#    if livre["prix"] == prix:
#        print(livre["titre"])






#   Quetion 2 :
#req = db.livres.find()
#for livre in req :
#    if livre["auteur"] == 'Naguib Mahfouz' or livre["annee_publication"] == 1980:
#        print(livre)

#   Quetion 3 :
#req = db.livres.find()
#for livre in req :
#    if livre["prix"] > 20 and livre["note"] > 4.5:
#        print(livre)

#   Quetion 4 :
#req = db.livres.find()
#for livre in req :
#    if livre["auteur"] == "Amin Maalouf" or livre["annee_publication"] > 1990:
#        print(livre)

#   Quetion 5 :
#req = db.livres.find()
#for livre in req :
#    if livre["genre"] == "Roman" and livre["note"] > 4.7:
#        print(livre)

#   Quetion 6 :
#req = db.livres.find()
#for livre in req :
#    if livre["auteur"] == "Tayeb Salih" or livre["genre"] == "Littérature féminine":
#        print(livre)





#   PARTIE 2 :

#  Quetion 1 :
#index1 = db.livres.create_index([("auteur",1)])
#print(index1)

#  Quetion 1 :
#index1 = db.livres.create_index([("auteur",1),("annee_publication",1)])
#print(index1)

#  Quetion 3 :
#index3 = db.livres.create_index([("note",1)])
#print(index3)





#   PARTIE 3 :

#  Quetion 3 :
req = db.livres.find().sort("annee_publication",1).limit(5)
for livre in req :
    print(livre)
    