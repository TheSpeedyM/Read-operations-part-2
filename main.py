file_read = open('Codingal.txt', 'r')
print("FILE IN READ MODE")
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt', 'w')
print("FILE IN WRITE MODE")
file_write.write("Codingal is a platform for learning coding.")
file_write.close()      


file_append = open('Codingal.txt', 'a')
print("FILE IN APPEND MODE")
file_append.write("It provides interactive coding challenges and projects.")
file_append.close()