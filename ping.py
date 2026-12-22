import subprocess
print('1.1.1.1')
subprocess.run(['ping','-c','3','1.1.1.1'])
print('google.com')
subprocess.run(['ping','-c','3','google.com'])