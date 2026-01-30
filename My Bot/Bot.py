import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# මෙතැනට BotFather ගෙන් ලැබුණු Token එක ඇතුළත් කරන්න
TOKEN = '7695529872:AAFxbd94RXjehqYCcIgEpQ5Sn7-UXn_aJ1k'

# අලුතින් එන අයට වෙල්කම් මැසේජ් එක යැවීම
async def welcome_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        await update.message.reply_text(f"සාදරයෙන් පිළිගන්න {member.full_name}! කරුණාකර ගෘප් එකේ නීති පිළිපදින්න.")

# ලින්ක් පරීක්ෂා කිරීම සහ රිමොව් කිරීම
user_warnings = {}

async def handle_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text or update.message.caption or ""

    # මැසේජ් එකේ ලින්ක් එකක් තිබේදැයි බැලීම
    if "http://" in text or "https://" in text or "t.me" in text:
        await update.message.delete() # ලින්ක් එක මැකීම
        
        if user_id not in user_warnings:
            user_warnings[user_id] = 1
            await update.message.reply_text(f"@{update.effective_user.username} කරුණාකර ලින්ක් ෂෙයාර් කරන්න එපා! මීළඟ වතාවේ ඔබව ඉවත් කරනු ලැබේ.")
        else:
            # දෙවැනි වතාවේදී රිමොව් කිරීම
            await context.bot.ban_chat_member(chat_id=update.effective_chat.id, user_id=user_id)
            await update.message.reply_text(f"{update.effective_user.full_name} නීති උල්ලංඝනය කළ නිසා ඉවත් කරන ලදී.")

def main():
    app = Application.builder().token(TOKEN).build()

    # නව සාමාජිකයින් සඳහා handler
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_member))
    
    # ලින්ක් සහිත මැසේජ් සඳහා handler
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_links))

    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
