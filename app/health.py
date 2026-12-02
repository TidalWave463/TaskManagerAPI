from fastapi import APIRouter

healthRouter = APIRouter(
    prefix="/api",
    tags=["Health"]
)

@healthRouter.get("/health")
def get_health():
    return {
        "200"
    }