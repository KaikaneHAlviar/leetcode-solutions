class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        code = []

        for s in strs:
            for c in s:
                code.append(str(ord(c)) + '.')

            code.append(',')

        return(''.join(code[:-1]))

        

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings.
        """
        text = ''
        result = s.split(',')

        for i, e in enumerate(result):
            temp = e.split('.')[:-1]
            print(temp)
            word = ''

            for v in temp:
                word = word + chr(int(v))

            result[i] = word
        
        return result

# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(strs))

# return ','.join(''.join(str(ord(c)) + '.' for c in s) for s in strs)

# return [''.join(chr(int(v)) for v in e.split('.')[:-1]) for e in s.split(',')]