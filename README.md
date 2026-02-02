# Python Security Lab: IP Filter

## Description
This project consists of a Python script developed to automate the updating of an access list (`allow_list.txt`). The script identifies and removes specific IP addresses that no longer have authorization to access the network.

## Technical Skills Demonstrated
* **File Handling:** Opening, reading, and overwriting `.txt` files in Python.
* **Data Processing:** Converting strings into lists and using list methods like `.remove()`.
* **Logic and Loops:** Implementing `for` loops and conditional `if` statements for precise data filtering.
* **Automation:** Streamlining administrative tasks through code to reduce manual errors.

## How it Works
1. The script reads the current IP addresses from a file.
2. It iterates through a "removal list" of unauthorized IPs.
3. If an unauthorized IP is found in the main list, it is removed.
4. The updated list is converted back to a string and saved to the original file.

---
*This lab is part of my practical training in Cybersecurity with Python.*
