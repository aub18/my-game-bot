import pexpect
import sys

# Bot ko start karein
child = pexpect.spawn('python', ['app.py'])
child.logfile = sys.stdout.buffer  # Railway logs mein output dikhane ke liye

try:
    # 1. Pehla sawal: Select Menu
    child.expect('Select:')
    child.sendline('3') # "3" matlab Start BR RANK matches
    
    # 2. Dusra sawal: Kitne matches khelne hain?
    child.expect('Matches per squad \(1–10000\):')
    child.sendline('999') # Yahan 999 ki jagah aap apna number daal sakte hain

    # 3. Ab bot apne aap matches khelna shuru kar dega
    child.interact()

except pexpect.TIMEOUT:
    print("Bot ne input maangne mein bahut time liya.")
except pexpect.EOF:
    print("Bot band ho gaya.")