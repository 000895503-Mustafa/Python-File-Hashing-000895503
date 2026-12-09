#Assignment-3
#Python-File-Hashing-000895503
#Python command line Project for creating file hashing value and check errors then compare it

import hashlib
from argparse import ArgumentParser



#The below functions used to generate a hash

def GenerateHash(FileName, algorithm):

    The_File_Hash = hashlib.new(algorithm)
    File_To_Input = open(FileName, "rb")
    File_With_Data = File_To_Input.read()
    The_File_Hash.update(File_With_Data)
    File_To_Input.close()
    return The_File_Hash.hexdigest()

# the below code to save the hashes to hashes.txt

def SaveHash(FileName, Algorithm, HashValue):
    
    Saved_Hashes = open("hashes.txt", "a")
    Saved_Hashes.write(FileName + "," + Algorithm  + "," + HashValue + "\n")
    Saved_Hashes.close()

#This code we used it to try compare between the hashes we saved
def compareHash(FileName, Algorithm, Hashvalue):
    Saved_Hashes = open("hashes.txt", "r")
    Saved_Data = Saved_Hashes.readlines()
    Saved_Hashes.close()
    for Line in Saved_Data:
        print (Line)

#this code to get the file name from the user
Parser = ArgumentParser(description="Generate a hash value for a file")

Parser.add_argument("FileName", help="file to generate a hash value for")

Parser.add_argument("--algorithm", default="sha256", help="Hashing algorithm to use")
Parser.add_argument("--save", action="store_true", help="Save the hash value to hashes.txt") 

MyArgs = Parser.parse_args()

#this part of the code to if the file is exist and to show the hash
try:
    HashValue = GenerateHash(MyArgs.FileName, MyArgs.algorithm)
    print(HashValue)

    if MyArgs.save:
        SaveHash(MyArgs.FileName, MyArgs.algorithm, HashValue)
        
except FileNotFoundError:
    print("Error: We can't find this file.")

compareHash("Interritytest.txt", "sha256", " ")
