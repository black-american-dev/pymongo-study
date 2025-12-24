from pymongo import MongoClient

client = MongoClient("localhost", 27017)

db = client.BiblioDB

auteurs = db.Auteurs

for auteur in auteurs.find() :
    print(auteurs)