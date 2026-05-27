import os
import telebot
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

# Your Telegram Bot Token provided by you
BOT_TOKEN = "8973964361:AAE_H3TLybnKFdZpWKKb6knwS_B5EJHgWV0"
bot = telebot.TeleBot(BOT_TOKEN)

# Handler to automatically approve join requests instantly
@bot.chat_join_request_handler()
def handle_join_request(message):
    try:
        # Automatically detects channel ID and approves the user
        bot.approve_chat_join_request(message.chat.id, message.from_user.id)
        print(f"Successfully Approved User: {message.from_user.first_name}")
    except Exception as e:
        print(f"Approval error: {e}")

# Dummy web server to keep Render service alive 24/7
class WebServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Auto Approve Bot is Running Live for @Tradecryptolife!")

def run_web_server():
    port = int(os.environ.get("PORT", 8080))
    server_address = ('', port)
    httpd = HTTPServer(server_address, WebServer)
    print(f"Web server started on port {port}...")
    httpd.serve_forever()

if __name__ == "__main__":
    # Running the web server in a background thread
    threading.Thread(target=run_web_server, daemon=True).start()
    
    # Starting the Telegram bot polling
    print("Telegram Auto Approve Bot Started Successfully...")
    bot.infinity_polling()
      
