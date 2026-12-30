with open(r"C:\Users\user\Desktop\Road To Cyber Security\Web Security\Authentication\password.txt",'r') as f:
    lines = f.readlines()
    print('[',end='')
    for i in range (0,len(lines)):
        if i != (len(lines)-1):    
            print(f"\"{lines[i].strip('\n')}\",",end='')
        else:
            print(f"\"{lines[i].strip('\n')}\"",end='')
    print(']')