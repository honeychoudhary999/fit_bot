from fastapi import FastAPI, Query, HTTPException
from .rq_client import queue
from .rag import process_query
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
# Add CORS middleware here

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # or ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"status": "server is up and running"}


@app.post("/chat")
def chat_query(
    query: str = Query(..., description="The Chat query of User")
):
    job = queue.enqueue(process_query, query)
    return {
        "status": "queued",
        "job_id": job.id,
        "message": "Your query is being processed"
    }


@app.get("/job-status")
def get_result(
    job_id: str = Query(..., description="JOB ID")
):
    job = queue.fetch_job(job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Invalid job_id or job not found")

    # Job still running
    if job.get_status() in ["queued", "started"]:
        return {
            "status": job.get_status(),
            "result": None,
            "message": "Job is still processing"
        }

    # Job failed
    if job.is_failed:
        return {
            "status": "failed",
            "result": None,
            "error": str(job.exc_info)
        }

    # Job finished
    return {
        "status": "finished",
        "result": job.return_value()
    }
