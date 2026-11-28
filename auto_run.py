import pexpect
import sys

# python3 use kiya hai
child = pexpect.spawn('python3', ['app.py'])
child.logfile = sys.stdout.buffer 

try:
    # 1. Menu check
    child.expect('Select:')
    child.sendline('3') 
    
    # 2. Matches check (r lagaya hai warning hatane ke liye)
    child.expect(r'Matches per squad \(1–10000\):')
    child.sendline('999') 

    child.interact()

except pexpect.TIMEOUT:
    print("Error: Bot ne exact message print nahi kiya jo hum dhoond rahe the.")
except pexpect.EOF:
    print("Error: Bot ka process band ho gaya.")
