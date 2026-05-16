import subprocess

if __name__ == '__main__':
    # subprocess.run('ls')
    # subprocess.run(['ls', '-a'])
    # p1 = subprocess.run(['ls', '-la'])
    # print(p1)
    # print(p1.args)
    # print(p1.returncode)
    # print(p1.stdout)


    # p2 = subprocess.run(['ls', '-la'], capture_output=True, text=True) # it captures the data in bytes
    # print(p2.stdout)
    # #print(p2.stdout.decode())   # it is converting it into a string


    # p3 = subprocess.run(['ls', '-la'], stdout=subprocess.PIPE, text=True)
    # print(p3.stdout)


    # with open('output.txt', 'w') as f:
    #     p4 = subprocess.run(['ls', '-la'], stdout=f, text=True)

    # p5 = subprocess.run(['ls', '-la', 'dne'], capture_output=True, text=True, check=True)   #dne : does not exits
    # # print(p5.returncode)
    # print(p5.stderr)

    # p6 = subprocess.run(['ls', '-la', 'dne'], stderr=subprocess.DEVNULL)
    # print(p6.stderr)

    p7 = subprocess.run(['cat', 'test.txt'], capture_output=True, text=True)
    # print(p7.stdout)

    p8 = subprocess.run(['grep', '-n', 'test'], capture_output=True, text=True, input=p7.stdout)
    print(p8.stdout)
