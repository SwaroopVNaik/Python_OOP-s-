#---------------------------------------Exception Handling---------------------------------------------------------------------------#
def check_age(age):
    if(age < 18):
        raise ValueError("Age is less then the allowed limit")
        # To throw an exception in Python we use "raise"

        # happy path code here
    print("Eligible for Voting")

def check_voting():
    try:
        check_age(16)
        # check_adhaar_photo(adhaar_photo)
        # check_voter_ID(Voter_ID)
        
        # happy path code here
        # business logic
        print("person is elgible for voting")
    except ValueError as e:
        print(e)

check_voting()