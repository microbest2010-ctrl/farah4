with open("story.txt","r")as file:
    print(file.read())

with open("story.txt","r")as file :
    for line in file :
        print(line)

word_count={}
with open("story.txt","r")as file :
    text = file.read()
    print(text)
    words=text.split()
    print(words)
    for i in words:
        if i in word_count:
            word_count[i] +=1
        else:
            word_count[i] =1
    print(word_count)

