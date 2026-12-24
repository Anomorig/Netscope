import subprocess
def ipping(ip,count):
    try:
        result1 = subprocess.run(['ping','-w','15','-c',str(count),'--',ip],timeout=20, capture_output=True, text=True)
        if result1.returncode == 0:
            print(result1.stdout.strip())
        else:
            print(result1.stderr)
    except Exception as error:
        print('error',error)
if __name__ == "__main__":
    ipping()