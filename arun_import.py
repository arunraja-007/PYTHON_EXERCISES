# IMPORT
# used to use the code created in multiple files  or other users within the organization
"""
import arun_hello_class
arun_hello_class.FunStuff.havefun(10)
"""

from arun_hello_class import FunStuff
FunStuff.havefun(10)



###########
"""
Import Exercise
I have a second file called turnup.py. Import this file, call the function emojify, and pass in the argument "Nick is cool!"
"""

from turnup import emojify

emojify("Nick is cool!")