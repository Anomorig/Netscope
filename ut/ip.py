import subprocess
service = ["ifconfig.me", "icanhazip.com", "ident.me", "api64.ipify.org"]
def ip(typ,n):
    try:
        result = subprocess.run(['curl','-sS',f'-{str(typ)}',service[n-1]], capture_output=True, text=True,timeout=15)
        if result.returncode == 0:
            print(result.stdout.strip())
        else:
            print(result.stderr)
    except Exception as error:
        print(f"error {error}")

