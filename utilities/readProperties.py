import configparser
config = configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfig():
    @staticmethod
    def getApplicationURl():
        url= config.get("commom info","baseURL")
        return url
    @staticmethod
    def getUsername():
        username= config.get("commom info","username")
        return username
    @staticmethod
    def getPassword():
        password= config.get("commom info","password")
        return password

