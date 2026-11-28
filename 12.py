import random
import string
def random_char():
    return random.choice(string.printable.strip())
    
i=int(input("the number of rows: "))
content="\n".join(["".join([random_char() for _ in range(20)]) for _ in range(i)])
with open("text.txt", "w") as f:
    f.write(content)
with open("copy_text.txt", "w") as f:
    f.write(content)