from main import app

items = []

@app.post('/items')
def create_item(item:str):
 items.append(item)
 return items