import pymongo
import os
from dotenv import load_dotenv
load_dotenv()
url = os.getenv('MONGODB_URL')

client = pymongo.MongoClient(url)

db = client['test_python']


