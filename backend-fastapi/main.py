from fastapi import FastAPI
from pydantic import BaseModel # Model de produto
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class Product(BaseModel):
    id: int
    name: str
    price: float

products = [
    {
        "id": 1,
        "name": "FIFA 22",
        "price": 20.00
    },
    {
        "id": 2,
        "name": "F1 25",
        "price": 20.00
    },
    {
        "id": 3,
        "name": "Battlefield",
        "price": 20.00
    },
    {
        "id": 4,
        "name": "Battlefront II",
        "price": 20.00
    },
    {
        "id": 5,
        "name": "Call of Duty",
        "price": 20.00
    },
]

lastId = 5

@app.get("/")
def helloWorld():
    return { "message": "Hello World" }

@app.get("/produtos", response_model=list[Product])
def getProducts():
    return products

@app.get("/produtos/{id}", response_model=Product) # Só vai aceitar se os tipos estiverem corretamente alinhados ao objeto Product
def getProductById(id: int):
    for product in products:
        if product["id"] == id:
            return product
    return { "error": "Produto não encontrado" }

class NewProduct(BaseModel):
    name: str
    price: float

@app.post("/produtos/")
def createProduct(product: NewProduct):
    global lastId
    newProduct = { "id": lastId + 1, "name": product.name, "price": product.price }
    products.append(newProduct)
    lastId += 1
    return newProduct