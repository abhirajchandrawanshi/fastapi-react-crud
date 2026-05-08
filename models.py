from pydantic import BaseModel
class product(BaseModel):
    id:int
    name:str
    description:str
    price:float
    quantity:int

    # def __init__(self, id:int, name:str, description:str, price:float, quantity:int):
    #     self.id = id
    #     self.name = name
    #     self.description = description
    #     self.price = price
    #     self.quantity = quantity      

    
          
    #  we can use the pydantic BaseModel to define our product model, which will automatically generate the __init__ method and other useful methods for us.