from pydantic import BaseModel


class UserCreate(BaseModel):
    email: str
    password: str
    role: str


class UserLogin(BaseModel):
    email: str
    password: str
class StartupCreate(BaseModel):
    name: str
    description: str


class StartupResponse(BaseModel):
    id: int
    name: str
    description: str
    owner_id: int

    class Config:
        from_attributes = True
class TaskCreate(BaseModel):
    title: str
    description: str
    assigned_to: int | None = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    startup_id: int
    assigned_to: int | None

    class Config:
        from_attributes = True
