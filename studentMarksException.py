class InvalidSelectionSci(Exception):
    def __str__(self):
        return 'Exception : Can not apply for Science Branch , percentage is less than 75%'
class InvalidSelectionComm(Exception):
    def __str__(self):
        return 'Exception : Can not apply for Commerce Branch , percentage is less than 55%'
class InvalidSelectionArts(Exception):
    def __str__(self):
        return 'Exception : Can not apply for Arts Branch , percentage is less than 35%'
    
class InvalidMobileNumber(Exception):
    def __str__(self):
        return 'Exception : Invalid Mobile Number , Please Try Again...'
    