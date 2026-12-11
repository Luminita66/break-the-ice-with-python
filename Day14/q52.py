class CustomException(Exception):
    def __init__(self,msg, **kwargs):
        super().__init__(**kwargs)
        self.message = msg
num=4
try:
    if num < 10:
        raise CustomException("Input is less than 10")
    elif num > 10:
        raise CustomException("Input is grater than 10")
except CustomException as ce:
    print("The error raised: " + ce.message)