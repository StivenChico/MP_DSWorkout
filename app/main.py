from fastapi import FastAPI
from app.core.exercise_router import router as exercise_router

app = FastAPI(
    title="DSWorkout AI",
    description="Pose estimation and exercise evaluation for gym exercises",
    version="0.1.0",
)

app.include_router(exercise_router, prefix="/exercise", tags=["Exercise Analysis"])

@app.get("/")
def root():
    return {"message": "DSWorkout AI API is running"}
