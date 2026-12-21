rbp = 0x7fffffffd530

def choice_fp(rbp, c):
    result_addr =  hex(rbp + (c * 8 ) - 0x20)
    return result_addr

for i in range(0,11):
    print(f"[{i}/10]: {choice_fp(rbp,i)}")