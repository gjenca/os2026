
# Vráti slovník meno užívateľa -> UID
def userid_dict():

    ret={}
    with open("/etc/passwd") as f:
        for line in f:
            fields=line.split(':')
            uname,uid=fields[0],fields[2]
            ret[uname]=uid
    return ret



