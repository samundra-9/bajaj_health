from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from models.request_models import BFHLRequest
from services.math_service import *
from services.ai_service import ask_ai
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

EMAIL = "samundra1614.be23@chitkarauniversity.edu.in"


@app.get("/health")
def health():
    return {
        "is_success": True,
        "official_email": EMAIL
    }


@app.post("/bfhl")
def bfhl(req: BFHLRequest):

    try:
        req.validate_one_key()

        if req.fibonacci is not None:
            data = fibonacci(req.fibonacci)

        elif req.prime is not None:
            data = get_primes(req.prime)

        elif req.lcm is not None:
            data = get_lcm(req.lcm)

        elif req.hcf is not None:
            data = get_hcf(req.hcf)

        elif req.AI is not None:
            try:
                data = ask_ai(req.AI)
            except Exception as e:
                print("AI failed:", str(e))
                data = "Unknown"

        else:
            raise HTTPException(status_code=400, detail="Invalid input")

        return {
            "is_success": True,
            "official_email": EMAIL,
            "data": data
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "is_success": False,
            "official_email": EMAIL,
            "data": None
        }
    )
    