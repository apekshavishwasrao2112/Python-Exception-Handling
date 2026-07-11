class InvalidAgeException(Exception):
    def __str__(self):
        return 'Exception : your age is< 18 exception..... '
    

class InvalidBalException(Exception):
    def __str__(self):
        return 'Exception : your acc bal is <1000  exception.....'