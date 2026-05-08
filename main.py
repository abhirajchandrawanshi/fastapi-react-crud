from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware   
from models import product
from database import engine, SessionLocal
import database_models
from sqlalchemy.orm import Session
app= FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:3000",
    "https://fastapi-frontend-ojwh.onrender.com"
],
    allow_methods=["*"],
    allow_headers=["*"],
)
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "welcome to this fastapi application"

products=[
    product(id=1, name="laptop", description="A high-performance laptop", price=1000.0, quantity=10),
    product(id=2, name="phone", description="A latest model phone", price=500.0, quantity=20),

    product(id=3, name="headphones", description="Noise-cancelling headphones", price=200.0, quantity=15),

    product(id=4, name="monitor", description="A 24-inch monitor", price=300.0, quantity=5)
]

def init_db():
    db=SessionLocal()
    
    count =db.query(database_models.Product).count()
    
    if count==0:
        for product in products:
           db.add(database_models.Product(**product.model_dump())) 
        db.commit()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:      
         db.close()


init_db()

@app.get("/products/")
def get_all_products(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()

    return db_products

@app.get("/products/{id}")
def get_product_by_id(id:int, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
            return db_product
    return "product not found"

@app.post("/products/")
def create_product(product:product, db:Session=Depends(get_db)):
   db.add(database_models.Product(**product.model_dump()))
   db.commit() 
   return product


@app.put("/products/{id}")
def update_product(id: int,product:product, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()   
    if db_product:
     db_product.name=product.name
     db_product.description=product.description
     db_product.price=product.price
     db_product.quantity=product.quantity
     db.commit()
     return "product updated successfully"
    else:
         return "product not found"
            
    

@app.delete("/products/{id}")
def delete_product(id:int, db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
            db.delete(db_product) 
            db.commit()
       
            return "product deleted successfully"
    else:
         return "product not found"