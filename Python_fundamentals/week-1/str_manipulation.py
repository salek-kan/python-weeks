#!/usr/bin/python3
"""String manupilation practice Using various techniques and methods"""
name: str = "James"
lastname: str = "Williams"
id_card: str = "ID: KL09989"
addr: str = "DREAM LAND NY 1009"

# string contaconation
fullname: str = lastname + name

# string slicing or stripe
id_num: str = id_card[4:]

# case conversion
address: str = addr[:10].lower() + addr[-8:]

# replace
lastname = lastname.replace("s", "")
print(f"Hi, I am {fullname:s},")
print(f"I live in {address:s},\nAnd my last name is actually {lastname:s}.")
