output_path = r'C:\Users\user\Desktop\Road To Cyber Security\Web Security\Authentication\output.txt'

with open(output_path, 'w') as out:

    print("###################UserNames###################", file=out)

    for i in range(0, 200):
        if i % 2 == 0:
            print('wiener', file=out)
        else:
            print('carlos', file=out)

    print('\n\n\n########################Passwords###############\n\n', file=out)

    with open(r'C:\Users\user\Desktop\Road To Cyber Security\Web Security\Authentication\password.txt', 'r') as f:
        lines = f.readlines()

    for i in range(0, 200):
        if i % 2 == 0:
            print("peter", file=out)
        else:
            x = int(i / 2)
            print(lines[x].strip(), file=out)

print("Done! Output written to output.txt")