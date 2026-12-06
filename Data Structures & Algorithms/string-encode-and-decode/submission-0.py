import base64, json

class Solution:

    def encode(self, strs: List[str]) -> str:
        return base64.b64encode(json.dumps(strs).encode()).decode() 

    def decode(self, s: str) -> List[str]:
        return json.loads(base64.b64decode(s.encode()).decode())
