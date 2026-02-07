import sys
import logging

sys.path.append('/a0')
from initialize import initialize_agent
from agent import AgentContext, UserMessage
from .config import Config

logger = logging.getLogger(__name__)
config_a0 = initialize_agent()

async def get_agent_response(chat_id, text, attachments=None, thread_id=None):
    context_id = f"{chat_id}:{thread_id}" if thread_id else str(chat_id)
    context = AgentContext.get(context_id)
    if not context:
        context = AgentContext(config=config_a0, id=context_id, name=f"Telegram_{context_id}")
    
    # Inject Overseerr and ABS info into context extras
    context.extras['overseerr_url'] = Config.OVERSEERR_URL
    context.extras['overseerr_api_key'] = Config.OVERSEERR_API_KEY
    context.extras['abs_url'] = Config.ABS_URL
    
    message = UserMessage(text, attachments=attachments or [])
    task = context.communicate(message)
    return await task.result()
