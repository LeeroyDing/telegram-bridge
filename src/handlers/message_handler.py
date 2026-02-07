import logging
import subprocess
import json
from telegram import Update
from telegram.ext import ContextTypes
from ..agent_client import get_agent_response

logger = logging.getLogger(__name__)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    
    user = update.message.from_user
    text = update.message.text
    chat_id = update.message.chat_id
    thread_id = update.message.message_thread_id
    
    logger.info(f"Incoming message from @{user.username} ({chat_id}): {text}")
    
    # Handle Note command/prefix
    if text.lower().startswith("note:") or text.lower().startswith("/note"):
        note_content = text.split(":", 1)[1].strip() if ":" in text else text.replace("/note", "").strip()
        if note_content:
            await update.message.reply_text("📝 Capturing note...")
            res = subprocess.run(["python3", "/root/abs_note.py", note_content], capture_output=True, text=True)
            await update.message.reply_text(res.stdout or res.stderr)
            return

    # Show typing status
    await context.bot.send_chat_action(chat_id=chat_id, action="typing", message_thread_id=thread_id)
    
    try:
        response = await get_agent_response(chat_id, text, thread_id=thread_id)
        logger.info(f"Agent response received (type: {type(response)})")
        
        if response:
            # If response is a JSON string, try to extract the text field
            if isinstance(response, str) and response.strip().startswith('{'):
                try:
                    data = json.loads(response)
                    if 'tool_args' in data and 'text' in data['tool_args']:
                        response = data['tool_args']['text']
                except:
                    pass
            
            logger.info(f"Sending response to Telegram: {response[:50]}...")
            await update.message.reply_text(response, parse_mode='Markdown')
        else:
            logger.warning("Agent returned an empty response.")
    except Exception as e:
        logger.error(f"Error in handle_message: {str(e)}", exc_info=True)
        await update.message.reply_text(f"⚠️ Error: {str(e)}")
