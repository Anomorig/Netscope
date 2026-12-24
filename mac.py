import subprocess
def checkmac():
    try:
        result= subprocess.run(["ip","-br","l"], capture_output=True, text=True,timeout=15)
        if result.returncode == 0:
            print(result.stdout.strip())
        else:
            print(result.stderr)
    except Exception as error:
        print('error',error)
if __name__ == "__main__":
    checkmac()