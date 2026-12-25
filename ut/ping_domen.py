import subprocess
def domping(domen,count,short=False):
    try:
        result = ['ping', '-w', '15', '-c', str(count)]
        if short:
            result.append('-q')
        result.append('--')
        result.append(domen)
        result2 = subprocess.run(result, timeout=20, capture_output=True, text=True)
        if result2.returncode == 0:
            if short:
                print(result2.stdout.splitlines()[3],':',result2.stdout.splitlines()[-1].split('/')[4])
            else:
                print(result2.stdout.strip())
        else:
            print((result2.stderr or ''))
            print((result2.stdout or ''))
    except Exception as error:
        print('error',error)

#if __name__ == "__main__":
   # domping()