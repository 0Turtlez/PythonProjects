# Slicing = create a substring by extracting elements from another string
#           indexing[] or slice()
#           [start:stop:step]
#           stop is exclusive to add 1

name = "Turtlez Games"
codeName = "Tauaratalaeaza**Gaamaeasa"
firstName = name[0:7]
lastName = name[8:]
decodedName = name[::1]
reversedName = name[::-1]

print(firstName)
print(lastName)
print(decodedName)
print(reversedName)

website1 = "https://www.thecoderschool.com"
#          0123456789012             43210 
#                      ^             ^
#                     start         stop
website2 = "https://www.google.com"
website3 = "https://www.youtube.com"

slice = slice(12,-4)
print(website1[slice])
print(website2[slice])
print(website3[slice])