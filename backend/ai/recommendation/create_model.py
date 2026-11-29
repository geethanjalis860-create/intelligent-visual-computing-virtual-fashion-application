import os
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer


products = pd.DataFrame([

    {
        "id":1,
        "name":"Black T Shirt",
        "brand":"Nike",
        "description":"Cotton casual t shirt",
        "price":799,
        "color":"Black",
        "gender":"Male",
        "occasion":"Casual",
        "rating":4.5
    },

    {
        "id":2,
        "name":"Blue Jeans",
        "brand":"Levis",
        "description":"Denim casual jeans",
        "price":1499,
        "color":"Blue",
        "gender":"Male",
        "occasion":"Casual",
        "rating":4.6
    },

    {
        "id":3,
        "name":"White Hoodie",
        "brand":"Puma",
        "description":"Winter hoodie",
        "price":1999,
        "color":"White",
        "gender":"Unisex",
        "occasion":"Winter",
        "rating":4.7
    },

    {
        "id":4,
        "name":"Red Party Dress",
        "brand":"Zara",
        "description":"Party wear dress",
        "price":2999,
        "color":"Red",
        "gender":"Female",
        "occasion":"Party",
        "rating":4.8
    }

])


# Create features

products["features"] = (
    products["brand"] + " " +
    products["description"] + " " +
    products["color"] + " " +
    products["occasion"]
)


vectorizer = CountVectorizer()

vectors = vectorizer.fit_transform(
    products["features"]
)


similarity = cosine_similarity(vectors)



path = os.path.dirname(__file__)


with open(
    os.path.join(path,"products.pkl"),
    "wb"
) as f:
    pickle.dump(products,f)



with open(
    os.path.join(path,"model.pkl"),
    "wb"
) as f:
    pickle.dump(similarity,f)



print("products.pkl and model.pkl created successfully")