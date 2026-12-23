import subprocess
try:
    print('1.1.1.1')
    result1 = subprocess.run(['ping','-w','15','-c','3','1.1.1.1'],timeout=20, capture_output=True, text=True)
    if result1.returncode == 0:
        print(result1.stdout.strip())
    else:
        print(result1.stderr)
    print('google.com')
    result2 = subprocess.run(['ping','-w','15','-c','3','google.com'],timeout=20, capture_output=True, text=True)
    if result2.returncode == 0:
        print(result2.stdout.strip())
    else:
        print(result2.stderr)
except Exception as error:
    print('error',error)