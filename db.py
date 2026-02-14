from pymongo import MongoClient

# Your MongoDB Atlas URI
MONGO_URI = "mongodb+srv://commander:COMMANDER00@cluster0.bbqab.mongodb.net/facedb"

try:
    # connect
    client = MongoClient(MONGO_URI)

    # test connection
    client.admin.command('ping')

    print("✅ MongoDB connection successful!")

    # optional: list databases
    print("Databases:", client.list_database_names())

except Exception as e:
    print("❌ MongoDB connection failed!")
    print("Error:", e)
