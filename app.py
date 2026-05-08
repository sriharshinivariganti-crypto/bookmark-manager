from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
CORS(app)

# --- 1. MongoDB Compass Connection ---
try:
    # This is the default address for MongoDB Compass (Local)
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    db = client['my_bookmarks_db'] # This creates a database named 'my_bookmarks_db'
    bookmarks_col = db["bookmarks"]    # This creates a collection named 'links'
    
    # Trigger a connection test
    client.server_info() 
    print("✅ Successfully connected to MongoDB Compass!")
except Exception as e:
    print(f"❌ Could not connect to MongoDB: {e}")

# --- 2. API Routes ---

# Home Route
@app.route('/')
def home():
    return "Bookmark Backend is Live!"

# GET: View all bookmarks
@app.route('/bookmarks', methods=['GET'])
def get_bookmarks():
    all_bookmarks = []
    for doc in bookmarks_col.find():
        all_bookmarks.append({
            "id": str(doc["_id"]),
            "title": doc.get("title"),
            "url": doc.get("url")
        })
    return jsonify(all_bookmarks)

# POST: Add a new bookmark
@app.route('/bookmarks', methods=['POST'])
def add_bookmark():
    data = request.json
    if not data or 'url' not in data:
        return jsonify({"error": "Missing URL"}), 400
    
    new_entry = {
        "title": data.get("title", "Untitled"),
        "url": data["url"]
    }
    result = bookmarks_col.insert_one(new_entry)
    return jsonify({"id": str(result.inserted_id), "status": "Bookmark saved!"}), 201

# DELETE: Remove a bookmark
@app.route('/bookmarks/<id>', methods=['DELETE'])
def delete_bookmark(id):
    bookmarks_col.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)