from fastapi import FastAPI
from .routes import router as items_router
from .database import get_client
import atexit


app = FastAPI(title="Shopping Items API")


app.include_router(items_router)




@app.on_event("shutdown")
def shutdown_db_client():
try:
client = get_client()
client.close()
except Exception:
pass