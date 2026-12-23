import subprocess
try:
    result= subprocess.run(["ip","-br","a"], capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(result.stderr)
except Exception as error:
    print('error',error)

