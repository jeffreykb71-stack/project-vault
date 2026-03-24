import os
from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from datetime import datetime
from dotenv import load_dotenv

# Load variables from .env (for local testing only)
load_dotenv()

app = Flask(__name__, template_folder='../templates')

# MongoDB Connection
# Vercel will pull MONGO_URI from its "Environment Variables" settings
MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client.ProjectVault

@app.route('/')
def index():
    try:
        # Fetching projects and sorting by newest first
        projects = list(db.ideas.find().sort("_id", -1))
    except Exception as e:
        print(f"DB Error: {e}")
        projects = []
    return render_template('index.html', projects=projects)

@app.route('/add-idea', methods=['POST'])
def add_idea():
    title = request.form.get('title')
    category = request.form.get('category')
    description = request.form.get('description')
    
    db.ideas.insert_one({
        "title": title,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    })
    return redirect('/')

# This is required for Vercel to treat this as a serverless function
def handler(event, context):
    return app(event, context)

if __name__ == "__main__":
    app.run(debug=True)