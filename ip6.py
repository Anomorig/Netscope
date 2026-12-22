import subprocess
try:
    subprocess.run(['curl','-6','ifconfig.me'],check=True)
except Exception as error:
    print(f"error {error}")