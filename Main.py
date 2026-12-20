
# Safe Inbox - Spam Detector

spam_words = ["win", "free", "prize", "lottery", "click here", "offer", "money", "urgent"]

def is_spam(message):
    message = message.lower()
    for word in spam_words:
        if word in message:
            return True
    
