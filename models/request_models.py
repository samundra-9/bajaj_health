from pydantic import BaseModel
from typing import Optional, List


class BFHLRequest(BaseModel):
    fibonacci: Optional[int] = None
    prime: Optional[List[int]] = None
    lcm: Optional[List[int]] = None
    hcf: Optional[List[int]] = None
    AI: Optional[str] = None

    def validate_one_key(self):
        keys = [self.fibonacci, self.prime, self.lcm, self.hcf, self.AI]
        if sum(x is not None for x in keys) != 1:
            raise ValueError("Exactly one key must be provided")
