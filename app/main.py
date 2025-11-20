from .server import app
import uvicorn
from dotenv import load_dotenv
def main():
    uvicorn.run(app,port=8080,host="localhost")
    
main()