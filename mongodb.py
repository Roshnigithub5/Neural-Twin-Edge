
from pymongo import MongoClient
from dotenv import load_dotenv
import streamlit as st
MONGO_URI= st.secrets["MONGO_URI"]

client=MongoClient(MONGO_URI)
db=client['NeuralTwinDB']
collection=db['machine_records']
