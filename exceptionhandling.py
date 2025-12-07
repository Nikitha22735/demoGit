
try:
    s = 100/a
    b ="hello"
    print(s)
    print(b[5])
except Exception as E:
    print("hello Indexerror got triggered", E)
finally:
    print("inside Finally")