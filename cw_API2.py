from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

# Define the DataBase 
user_db = {
    1: {"Name": "Abhishek", "Age": 37},
    2: {"Name": "ShriHari", "Age": 40}, 
    3: {"Name": "Krishna", "Age": 41}
}

# Use the Pydantic model to define the datatypes 
class User(BaseModel): 
    Name: str
    Age: int


#Add data 
@app.post("/user/data/add/{user_id}")
def data_addition(user_id:int, user:User):
    try:  
        if user_id not in user_db: 
            user_db[user_id] = user.dict()
            print(user_db)
            return {"Message": f"The user with {user_id} has been updated successfully"}
            
        else: 
            return {"Message": f"The user ID {user_id} already exists"}
            print(user_db)
    except Exception as e: 
        print(str(e))
    

# Update the data 
@app.put("/user/update/{user_id}")
def data_update(user_id: int, user: User): 
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"Message": f"The {user_id} has been successfully updated"}
    else: 
        return {"Message": "User record not found"}
    
# Deleting user details 
@app.delete("/user/data/delete/{user_id}")
def delete_data(user_id:int): 
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"Message": f"User {user_id} deleted successfully"}
    else: 
        return {"User not found"}