
import hashlib
from argparse import ArgumentParser

#print(hashlib.algorithms_available)

#MyHash = hashlib.sha256()

def GenerateHash(FileName):

    MyHash = hashlib.sha256()
    MyFile = open(FileName, "rb")
    FileData = MyFile.read()
    MyHash.update(FileData)
    MyFile.close()
    return MyHash.hexdigest()

Parser = ArgumentParser(description="Generate a hash value for a file")

Parser.add_argument("FileName", help="file to generate a hash value for")
MyArgs = Parser.parse_args()
print(GenerateHash(MyArgs.FileName))
