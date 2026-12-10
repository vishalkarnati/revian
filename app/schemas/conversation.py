from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ConversationResponse(BaseModel):

    conversation_id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)