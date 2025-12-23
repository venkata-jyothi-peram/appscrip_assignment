from fastapi import HTTPException, status, Security
from fastapi.security.api_key import APIKeyHeader

API_KEY = "secret123"

api_key_scheme = APIKeyHeader(name="x-api-key", auto_error=False)

def verify_api_key(api_key: str = Security(api_key_scheme)):
    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )
    return api_key
