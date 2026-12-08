# Python-File-Hashing-000895503

Python command line Project for creating and verifying file hashing value....



This is the Python Hashing File, this file created to generate SHA-256 or SHA-512 value for a file.



This Python Hashing file can display hashes on screen and can also save them in a file (text file).





Imported Model



I used hashlib: used this model to generate SHA-256 or SHA-512 value for a file.



I used argparse: used this model to allow any user to enter file name and chose hashing algorithm.





How you can use this program



Open command Prompt (CMD) from the fie contain both files FlileHash.py and Integritytest.txt



Then run 





python FileHash.py IntegrityTest.txt



=============================================================



To Generate SHA-512 please use this command:



python FileHash.py IntegrityTest.txt --algorithm sha512



=============================================================

To Save Hashes please use:



python FileHash.py IntegrityTest.txt --save



=============================================================



Reflection:



While working on file hashing project, I've learned many skills about hashing, file management handling, and how to use the command arguments. Many challenges I've faced and one of them hoe to deal and fix error with my codes, like with variable names and identitation. another challenge was the that made some problems to me while write the code is the pathes for the files while saving the hashes values. One of the hardest parts in this project is the (comparing hashes part) after generated new one and compare it with the saved hashes, I completed that part but still need more modification to become more efficient. I used the skilled we learned from module one how to use GitHub to save my work and update or track it when needed along with looking for errors and fix it.





