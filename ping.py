import subprocess
print('1.1.1.1')
subprocess.run(['ping','-w','15','-c','3','1.1.1.1'],timeout=20)
print('google.com')
subprocess.run(['ping','-w','15','-c','3','google.com'],timeout=20)