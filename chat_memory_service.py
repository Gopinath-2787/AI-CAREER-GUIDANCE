from database.chat_history_model import ChatHistory
from database.db import db


def save_message(user_id, role, message):
    chat = ChatHistory(user_id=user_id, role=role, message=message)
    db.session.add(chat)
    db.session.commit()


def get_chat_history(user_id):

    chats = ChatHistory.query.filter_by(user_id=user_id).all()

    history = []
    for chat in chats:
        history.append({
            "role": chat.role,
            "content": chat.message
        })

    return history
