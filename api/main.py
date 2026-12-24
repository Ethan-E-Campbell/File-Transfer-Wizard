from fastapi import FastAPI
from pydantic import BaseModel
from backend.encrypt import key_options_default
from backend.create_keys import create_pgp_key_pair, create_ssh_key_pair
app = FastAPI()


class CreatePGPKeyRequest(BaseModel):
    key_type: str
    key_length: int
    name_email: str
    name_real: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/create_pgp_key_pair")
def create_pgp_key(request: CreatePGPKeyRequest) -> dict[str, str]:
    fingerprint = create_pgp_key_pair(request.key_type, request.key_length, request.name_email, request.name_real)
    return {"fingerprint": fingerprint}


@app.post("/v1/create_ssh_key_pair")
def create_ssh_key() -> dict[str, str]:
    return create_ssh_key_pair()


@app.get("/v1/keys")
def list_keys() -> list[str]:
    return key_options_default()

# @app.get("/v1/keys")
# def list_keys() -> list[str]:
#     return key_options_default()

# @app.get("/v1/keys")
# def list_keys() -> list[str]:
#     return key_options_default()
