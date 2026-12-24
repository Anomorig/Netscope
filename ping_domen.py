import subprocess
def domping():
    try:
        result2 = subprocess.run(['ping','-w','15','-c','3','google.com'],timeout=20, capture_output=True, text=True)
        if result2.returncode == 0:
            print(result2.stdout.strip())
        else:
            print(result2.stderr)
    except Exception as error:
        print('error',error)

if __name__ == "__main__":
    domping()