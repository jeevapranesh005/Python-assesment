from data_validator import *
from data_processor import *

records = []

n = int(input("Enter number of records : "))

for i in range(n):

    print(f"\nEnter Record {i+1}")

    usn = input("Enter USN : ")
    name = input("Enter Name : ")
    email = input("Enter Email : ")
    phone = input("Enter Phone : ")

    try:
        validate_usn(usn)
        validate_email(email)
        validate_phone(phone)
        records.append((usn,name,email,phone))

        print("Record Added Successfully")

    except InvalidFieldError as e:
        print("Error :",e)
        continue


records = tuple(records)

processed_records = process_records(records)

print("\n== SUMMARY TABLE ==\n")

print("USN\t\tNAME\tEMAIL\t\t\tPHONE\t\tUSERNAME\tDOMAIN")


for rec in processed_records:

    usn,name,email,phone,email_info = rec
    username,domain = email_info

    print(f"{usn}\t{name}\t{email}\t{phone}\t{username}\t\t{domain}")