# Python Regular Expressions (re Module) — Complete Examples (Day 18)
# Prepared for: Estiak Ahamed Tasin

import re

# ==========================================
# 1. METHODS IN 're' MODULE
# (match, search, findall, sub, split)
# ==========================================
txt = "I love to teach python and javaScript"

# re.match() — searches only at the beginning of the string
match = re.match("I love to teach", txt, re.I)
print("1. re.match() :", match)
if match:
    start, end = match.span()
    print("   Matched substring:", txt[start:end])

print("   re.match() no match:", re.match("I like to teach", txt, re.I))

# re.search() — searches anywhere in the string (including multiline)
txt_multi = """Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language"""

search_obj = re.search("first", txt_multi, re.I)
print("\n2. re.search():", search_obj)
if search_obj:
    s, e = search_obj.span()
    print("   Found word:", txt_multi[s:e], "at span", (s, e))

# re.findall() — returns all matches as a list
print("\n3. re.findall() 'language':", re.findall("language", txt_multi, re.I))
print("   re.findall() 'python'  :", re.findall("python", txt_multi, re.I))
print("   re.findall() '[Pp]ython':", re.findall("[Pp]ython", txt_multi))

# re.sub() — replaces matches within a string
replaced = re.sub("Python|python", "JavaScript", txt_multi, re.I)
print("\n4. re.sub() replaced:\n", replaced)

dirty_txt = """%I a%m te%%a%%che%r% a%n%d %% I l%o%ve te%ach%ing.
T%he%re i%s n%o%th%ing as r%ewarding a%s e%duc%at%i%ng a%n%d e%m%p%ow%er%ing p%e%o%ple."""
cleaned_txt = re.sub("%", "", dirty_txt)
print("\n   re.sub() cleaned:\n", cleaned_txt)

# re.split() — splits string at match points
print("\n5. re.split() lines:", re.split("\n", cleaned_txt))


# ==========================================
# 2. WRITING REGEX PATTERNS & METACHARACTERS
# ==========================================
fruit_txt = "Apple and banana are fruits. An old cliche says an apple a day a doctor way has been replaced by a banana a day keeps the doctor far far away."
print("\n6. Square brackets & Or ([Aa]pple|[Bb]anana):", re.findall(r"[Aa]pple|[Bb]anana", fruit_txt))

date_txt = "This regular expression example was made on December 6,  2019 and revised on July 8, 2021"
print("7. Escape \\d (single digits) :", re.findall(r"\d", date_txt))
print("   Escape \\d+ (full numbers) :", re.findall(r"\d+", date_txt))

short_txt = "Apple and banana are fruits"
print("8. Period [a].  :", re.findall(r"[a].", short_txt))
print("   Period [a].+ :", re.findall(r"[a].+", short_txt))
print("   Star   [a].* :", re.findall(r"[a].*", short_txt))

email_txt = """I am not sure if there is a convention how to write the word e-mail.
Some people write it as email others may write it as Email or E-mail."""
print("9. Optional ? ([Ee]-?mail):", re.findall(r"[Ee]-?mail", email_txt))

print("10. Quantifier \\d{4}  :", re.findall(r"\d{4}", date_txt))
print("    Quantifier \\d{1,4}:", re.findall(r"\d{1,4}", date_txt))

print("11. Caret ^This (starts with)   :", re.findall(r"^This", date_txt))
print("    Caret [^A-Za-z ]+ (negation):", re.findall(r"[^A-Za-z ]+", date_txt))
