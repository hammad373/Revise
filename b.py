def check_password(p):
    if len(p)>=5:
        return "Valid"
    else:
        return "Too Short"