import subprocess
def domping(domen,count):
    try:
        result2 = subprocess.run(['ping','-w','15','-c',str(count),'--',domen],timeout=20, capture_output=True, text=True)
        if result2.returncode == 0:
            print(result2.stdout.strip())
        else:
            print(result2.stderr)
    except Exception as error:
        print('error',error)

if __name__ == "__main__":
    domping()