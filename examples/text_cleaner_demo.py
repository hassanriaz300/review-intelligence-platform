from review_intelligence.preprocessing.text_cleaner import clean_text


text = "   I loved    the cafe\u0301 scene. \n "

print("Original:", repr(text))
print("Cleaned:", repr(clean_text(text)))
