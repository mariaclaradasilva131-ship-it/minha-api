from pydantic import BaseModel


class Message(BaseModel):
    message: str


class Aluno(BaseModel):
    matricula: str
    nome: str
