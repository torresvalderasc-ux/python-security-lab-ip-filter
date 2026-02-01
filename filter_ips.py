# Name of the file containing the access list
import_file = "allow_list.txt"

# List of IP addresses that must be removed
remove_list = ["192.168.1.10", "192.168.1.20"]

# 1. Open the file and read the content
with open(import_file, "r") as file:
    ip_addresses = file.read()

# 2. Convert the string into a list
ip_addresses = ip_addresses.split()

# 3. Iterate through the removal list
for element in remove_list:
    # Check if the IP is in our allow list
    if element in ip_addresses:
        # If it is present, remove it
        ip_addresses.remove(element)

# 4. Convert the list back into a string
ip_addresses = " ".join(ip_addresses)

# 5. Overwrite the file with the clean list
with open(import_file, "w") as file:
    file.write(ip_addresses)

print("The IP list has been successfully updated.")
