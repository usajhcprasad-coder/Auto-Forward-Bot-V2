from os import environ 

class Config:
    API_ID = environ.get("API_ID", "33380425")
    API_HASH = environ.get("API_HASH", "477bc3f0a353ba09e0888ca3e713fbb8")
    BOT_TOKEN = environ.get("BOT_TOKEN", "") 9183394241:AAGc4Zx2uCUIvLP3ZDlXTIO7WD7ETwHbcm4
    BOT_SESSION = environ.get("BOT_SESSION", "bot") 
    DATABASE_URI = environ.get("DATABASE", "mongodb+srv://usajhcprasad_db_user:uPaS2Rn7ZSCkeqgU@cluster0.mongodb.net/?retryWrites=true&w=majority")
    DATABASE_NAME = environ.get("DATABASE_NAME", "forward-bot")
    BOT_OWNER_ID = [int(id) for id in environ.get("BOT_OWNER_ID", '6964148334').split()]

class temp(object): 
    lock = {}
    CANCEL = {}
    forwardings = 0
    BANNED_USERS = []
    IS_FRWD_CHAT = []
    
