from fastapi import FastAPI
from pydantic import BaseModel
from backend.encrypt import key_options_default
from backend.encrypt import encrypt_file as encrypt_file_with_key
from backend.create_keys import create_pgp_key_pair, create_ssh_key_pair
from backend.decrypt import decrypt_file as decrypt_encrypted_file
app = FastAPI()


class CreatePGPKeyRequest(BaseModel):
    key_type: str
    key_length: int
    name_email: str
    name_real: str


class CreateSSHKeyRequest(BaseModel):
    key_name: str


class DecryptFileRequest(BaseModel):
    file_data: str
    fingerprint: str
    output_file_name_with_ext: str
    output_path: str | None = None


class EncryptFileRequest(BaseModel):
    key_id: str
    file_byte_data: bytes
    file_name: str
    output_file_name_with_ext: str
    output_path: str | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/v1/keys")
def list_keys() -> list[str]:
    return key_options_default()

@app.post("/v1/create_pgp_key_pair")
def create_pgp_key(request: CreatePGPKeyRequest) -> dict[str, str]:
    fingerprint = create_pgp_key_pair(request.key_type, request.key_length, request.name_email, request.name_real)
    return {"fingerprint": fingerprint}


@app.post("/v1/create_ssh_key_pair")
def create_ssh_key(request: CreateSSHKeyRequest) -> dict[str, str]:
    result = create_ssh_key_pair(request.key_name)
    return {"public_key_path": result}


@app.post("/v1/decrypt_file")
def decrypt_file(request: DecryptFileRequest) -> dict[str, str]:
    result, decrypted_file_path = decrypt_encrypted_file(request.file_data, request.fingerprint, request.output_file_name_with_ext, request.output_path)
    return {"Result": result, "Decrypted File Path": decrypted_file_path}


@app.post("/v1/encrypt_file")
def encrypt_file(request: EncryptFileRequest) -> dict[str, str]:
    result, encrypted_file_path = encrypt_file_with_key(request.key_id, request.file_byte_data, request.file_name, request.output_file_name_with_ext, request.output_path)
    return {"Result": result, "Encrypted File Path": encrypted_file_path}
