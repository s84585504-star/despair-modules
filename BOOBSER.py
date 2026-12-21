# meta developer: @hid000
# meta name: BOOBS
# meta description: СИСЬКИ! СИСЬКИ! СИСЬКИ!

from hikkatl.types import Message
from .. import loader, utils
import random

@loader.tds
class BOOBSMod(loader.Module):
    """СИСЬКИ! СИСЬКИ! СИСЬКИ!"""

    strings = {
        "name": "BOOBS",
        "loading": " Ищу сиськи...",
    }

    async def client_ready(self, client, db):
        self.client = client

    @loader.command("boobs")
    async def boobscmd(self, message: Message):
        """рандомные сиськи"""
        await utils.answer(message, self.strings("loading"))
        
        try:
            channel = await self.client.get_entity("boobs2d")
            messages = await self.client.get_messages(channel, limit=300)
            
            photo_messages = [msg for msg in messages if msg.photo]
            
            if not photo_messages:
                await utils.answer(message, "😔 Не нашёл сисек в канале...")
                return
            
            random_photo = random.choice(photo_messages)
            
            await message.delete()
            
            caption = 'НАШЁЛ СИСЬКИ <tg-emoji emoji-id="5436299462718794117">💕</tg-emoji>'
            
            await self.client.send_file(
                message.chat_id,
                random_photo.photo,
                caption=caption,
                reply_to=message.reply_to_msg_id if message.is_reply else None
            )
            
        except Exception as e:
            await utils.answer(message, f"❌ Ошибка: {str(e)}")