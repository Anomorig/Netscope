import subprocess
def ipping(ip,count,short=False):
    try:
        result = ['ping','-w','15','-c',str(count)]
        if short:
            result.append('-q')
        result.append('--')
        result.append(ip)
        result1 = subprocess.run(result,timeout=20, capture_output=True, text=True)
        if result1.returncode == 0:
            if short:
                print(result1.stdout.splitlines()[3],':',result1.stdout.splitlines()[-1].split('/')[4])
            else:
                print(result1.stdout.strip())
        else:
            print((result1.stderr or ''))
            print((result1.stdout or ''))
    except Exception as error:
        print('error',error)
#if __name__ == "__main__":
    #ipping()import subprocess
