from flask import Flask, render_template_string, request, jsonify
import sqlite3

app = Flask(__name__)

# Database Initialization
def init_db():
    conn = sqlite3.connect('chat_logs.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            bot_response TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Rule-based Response Logic
def get_bot_response(message):
    msg = message.lower().strip()
    
    if msg in ['hi', 'hello', 'hy', 'hey']:
        return "Hello! Welcome to Customer Support. How can I help you today?"
    elif 'help' in msg or 'support' in msg:
        return "Sure, I can help you! Please describe the issue you are facing."
    elif 'status' in msg or 'order' in msg:
        return "To track your order status, please provide your 8-digit Order ID."
    elif 'refund' in msg or 'return' in msg:
        return "Our refund policy allows returns within 7 days of delivery. Would you like to initiate a return?"
    elif 'thank' in msg or 'thanks' in msg:
        return "You're welcome! Let me know if you need anything else."
    else:
        return "I'm sorry, I didn't quite understand that. Can you rephrase your question?"

# HTML Frontend
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>AI Chatbot</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; background: #f4f7f6; margin: 0; padding: 20px; display: flex; justify-content: center; }
        .chat-container { width: 100%; max-width: 500px; background: white; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); overflow: hidden; }
        .chat-header { background: #007bff; color: white; padding: 15px; text-align: center; font-size: 18px; font-weight: bold; }
        .chat-box { height: 350px; padding: 15px; overflow-y: auto; border-bottom: 1px solid #ddd; }
        .message { margin-bottom: 15px; line-height: 1.4; }
        .user-msg { color: #333; font-weight: bold; }
        .bot-msg { color: #0056b3; }
        .input-area

