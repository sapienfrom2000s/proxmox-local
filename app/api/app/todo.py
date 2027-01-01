from dataclasses import dataclass, field
from datetime import datetime, timezone
import uuid


@dataclass
class Todo:
    title: str
    done: bool = False
    id: str = field(default_factory=lambda: uuid.uuid4().hex)
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
