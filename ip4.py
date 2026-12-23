import subprocess
try:
    result = subprocess.run(['curl','-4','ifconfig.me'],check=True, capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(result.stderr)
except Exception as error:
    print(f"error {error}")
