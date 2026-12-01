import random
def special_characters(attempt):
    specials = set("!@#$%^&*()_+{}:\"<>?[];\\|,./`~")
    return (bool(set(attempt) & specials))

def password_test(attempt):
    if len(attempt) > 16 or len(attempt) < 8:
        print("Invalid Password")
    elif special_characters(attempt) and any(i.isupper() for i in attempt) and any(i.islower() for i in attempt):
        shuffled = ''.join(random.sample(attempt, len(attempt)))
        print(f"Your password is {shuffled}")
    else:
        print("Invalid Password")



attempt = input("Enter your password: ")
password_test(attempt)



