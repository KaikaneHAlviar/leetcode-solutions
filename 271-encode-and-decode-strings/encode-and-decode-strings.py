class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        return ','.join(''.join(str(ord(c)) + '.' for c in s) for s in strs)

        

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings.
        """
        return [''.join(chr(int(v)) for v in e.split('.')[:-1]) for e in s.split(',')]



# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(strs))

# return ','.join(''.join(str(ord(c)) + '.' for c in s) for s in strs)

# return [''.join(chr(int(v)) for v in e.split('.')[:-1]) for e in s.split(',')]