from fastapi from APIRouter

router = APIRouter()
router.get("/auth/verify")
def auth_route():
    
    return {"message": "Auth route"}
