from sqlmodel import SQLModel, Field

class BaseChat(SQLModel):
    userPrompt: str
    response: str

class Chat(BaseChat, table=True):
    id: int = Field(default=None, nullable=False, primary_key=True)

class createMsg(Chat):
    pass