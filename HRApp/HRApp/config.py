import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "hr_secret_key"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:root@localhost:3306/HRApp"

    SECRET_KEY = 'this_should_be_random_and_secret'

    SQLALCHEMY_TRACK_MODIFICATIONS = False


print(Config.SQLALCHEMY_DATABASE_URI)



