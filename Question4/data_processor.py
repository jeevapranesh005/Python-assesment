

def process_records(records):

    processed = []

    for rec in records:

        usn,name,email,phone = rec

        username = email.split("@")[0]
        domain = email.split("@")[1]

        email_info = [username,domain]
        processed.append((usn,name,email,phone,email_info))

    return tuple(processed)