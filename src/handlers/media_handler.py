import os
import logging
import requests
from telegram import Update
from telegram.ext import ContextTypes
from ..agent_client import get_agent_response
from ..config import Config

logger = logging.getLogger(__name__)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.photo:
        return
    
    chat_id = update.message.chat_id
    thread_id = update.message.message_thread_id
    photo = update.message.photo[-1]
    
    file = await context.bot.get_file(photo.file_id)
    ext = file.file_path.split('.')[-1]
    local_path = f"/tmp/telegram_photo_{photo.file_id}.{ext}"
    await file.download_to_drive(local_path)
    
    logger.info(f"Photo received, saved to {local_path}")
    
    caption = update.message.caption or "Identify this media/poster."
    await context.bot.send_chat_action(chat_id=chat_id, action="typing", message_thread_id=thread_id)
    
    response = await get_agent_response(chat_id, caption, attachments=[local_path], thread_id=thread_id)
    if response:
        await update.message.reply_text(response)
    
    if os.path.exists(local_path): os.remove(local_path)

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or (not update.message.document and not update.message.audio):
        return
    
    doc = update.message.document or update.message.audio
    chat_id = update.message.chat_id
    thread_id = update.message.message_thread_id
    
    file = await context.bot.get_file(doc.file_id)
    local_path = f"/tmp/{doc.file_name}"
    await file.download_to_drive(local_path)
    
    logger.info(f"File received: {doc.file_name}, uploading to ABS...")
    await update.message.reply_text(f"⏳ Uploading '{doc.file_name}' to Audiobookshelf...")

    try:
        headers = {"Authorization": f"Bearer {Config.ABS_TOKEN}"}
        # Search for existing item to merge
        search_url = f"{Config.ABS_URL.rstrip('/')}/api/libraries/{Config.ABS_LIB_ID}/search?q={doc.file_name}"
        search_res = requests.get(search_url, headers=headers).json()
        results = search_res.get('book', [])
        
        data = {"library": Config.ABS_LIB_ID, "folder": Config.ABS_FOLDER_ID, "title": doc.file_name}
        if results:
            meta = results[0]['libraryItem']['media']['metadata']
            data.update({"title": meta.get('title'), "author": meta.get('authorName')})

        with open(local_path, 'rb') as f:
            files = {'file': f}
            upload_url = f"{Config.ABS_URL.rstrip('/')}/api/upload"
            response = requests.post(upload_url, headers=headers, data=data, files=files)
            
        if response.status_code == 200:
            await update.message.reply_text(f"✅ Successfully uploaded and matched: {data['title']}")
        else:
            await update.message.reply_text(f"❌ ABS Upload failed: {response.text}")
    except Exception as e:
        await update.message.reply_text(f"⚠️ Error: {str(e)}")
    finally:
        if os.path.exists(local_path): os.remove(local_path)
