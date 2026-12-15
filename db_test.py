from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
db = client["TUFAN_db"]
collection = db['users']
collection.insert_one({"name": "Tufan","age": 20,"city": "sanaa", "project": "TUFAN AI"})
print('تم الاتصال بنجاح')
print('عدد المستندات',collection.count_documents({}))
for doc in collection.find():
    print(doc)