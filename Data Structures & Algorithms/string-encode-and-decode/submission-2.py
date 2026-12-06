import base64, json

class Solution:

    def encode(self, strs: List[str]) -> str:
        # return base64.b64encode(json.dumps(strs).encode()).decode() 
        res = []

        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        # return json.loads(base64.b64decode(s.encode()).decode())

        res = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j+=1

            length = int(s[i:j])
            i = j + 1

            j = i + length
            res.append(s[i:j])

            i = j
        return res
