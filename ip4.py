import subprocess
try:
    subprocess.run(['curl','-4','ifconfig.me'],check=True)
except Exception as error:
    print(f"error {error}")

