class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        # convert str to list, take ASCII of each char as list. Multiply ASCII by 1/10th the value of its right neighbor
        # If it is .length - 1 letter, multiply by 1/10 of 0th letter.
        # split numbers with ,

        #return '321 1231514 1231512'
        # the first string of numbers dictates the length of each sequential string of numbers

        # period . for char comma , for spaces

        # code = [str(ord(c)) + '.' for word in strs for c in word]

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