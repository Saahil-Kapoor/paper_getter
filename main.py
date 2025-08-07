from pypdf import PdfReader
from autocorrect import Speller
spell = Speller()

# creating a pdf reader object
reader = PdfReader('end_sem_minig.pdf')

# printing number of pages in pdf file
print(len(reader.pages))
pages = len(reader.pages)

# getting a specific page from the pdf file

for i in range(pages):
    page = reader.pages[i]
    text = page.extract_text().splitlines()[:10]
    contains = False
    for line in text:
        corrected = spell(line) 
        #print(corrected)
        lst = corrected.split(" ")
        for j in lst:
            if(j == "National" or j == "Title"):
                contains = True
            if contains:
                break
        if contains:
            break
    if contains:
        joined_text = ' '.join(text)
        corrected = spell(joined_text) 
        print(corrected) 
    print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

# extracting text from page


