from fastapi import HTTPException
from backend.wordbank import valid_words


def validate(guesses,puzzle_words) -> list:
    validated=[]
    
    for guess in guesses:
        guess=guess.strip()
        guess=guess.lower()

        #check if guesses are in wordbank
        if guess in puzzle_words['words']:
            raise HTTPException(
                status_code=400,
                detail="Cannot use a puzzle word."
            )

        #checks for empty guesses
        if guess == '':
            raise HTTPException(
                status_code=400,
                detail="Missing word(s)."
            )

        #checks for nums or special characters
        if not guess.isalpha():
            raise HTTPException(
                status_code=400,
                detail="No numbers or special characters"
            )    

        #checks word length
        if len(guess) > 15:
            raise HTTPException(
                status_code=400,
                detail="15 character limit"
            )     

        if guess not in valid_words:
            raise HTTPException(
                status_code=400,
                detail="Word not found."
            )
        validated.append(guess)

    #check for duplicate guesses
    if len(set(validated)) != len(validated):
        raise HTTPException(
            status_code=400,
            detail="No duplicate guesses."
        )
    
    return validated



    



