from pymongo import MongoClient

client = MongoClient('10.252.88.50', 27017)

db = client['airo']

coll = db['names']