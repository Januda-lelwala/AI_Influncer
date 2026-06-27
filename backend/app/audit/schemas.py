from pydantic import BaseModel


class AuditLogRead(BaseModel):
    id: int
    action: str
    resource_type: str
    resource_id: str
