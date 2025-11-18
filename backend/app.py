from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json, random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

with open('data/sample_data.json', 'r') as f:
    data = json.load(f)

@app.get('/data')
def get_data():
    return data

@app.get('/data/random')
def get_random_data():
    return random.choice(data)
