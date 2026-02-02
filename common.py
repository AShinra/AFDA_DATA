import streamlit as st
from pymongo import MongoClient


@st.cache_resource
def get_client():
    client = MongoClient(st.secrets["mongodb"]["uri"])
    return client

@st.cache_resource
def connect_mongodb():
    client = get_client()
    return client['afda_db']

@st.cache_resource
def get_collection(collection_name):
    db = connect_mongodb()
    return db[collection_name]