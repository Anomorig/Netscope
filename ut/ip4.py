import subprocess
def ip_4():
    try:
        result = subprocess.run(['curl','-sS','-4','ifconfig.me'], capture_output=True, text=True,timeout=15)
        if result.returncode == 0:
            print(result.stdout.strip())
        else:
            print(result.stderr)
    except Exception as error:
        print(f"error {error}")
if __name__ == "__main__":
    ip_4()
