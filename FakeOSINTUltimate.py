# requires: faker pillow aiohttp
# meta developer: @hid000
import asyncio
import io
import os
import random
import aiohttp
from faker import Faker
from PIL import Image, ImageDraw, ImageFont
from hikkatl.types import Message
from .. import loader, utils

fake = Faker("ru_RU")


@loader.tds
class FakeOSINTUltimateModule(loader.Module):
    """максимально детализированный модуль фейкового осинт пробива"""

    strings = {
        "name": "FakeOSINTUltimate",
        "author": "@hid000",
    }

    __author__ = "@hid000"

    def __init__(self):
        self.config = loader.ModuleConfig(
            loader.ConfigValue(
                "custom_bg_url",
                "",
                "прямая ссылка на свой фон (например, с x0.at)",
                validator=loader.validators.String(),
            ),
            loader.ConfigValue(
                "edit_delay",
                1.3,
                "задержка между этапами сканирования (сек)",
                validator=loader.validators.Float(minimum=1.0),
            ),
        )

    async def client_ready(self, client, db):
        self._client = client

    def _get_font(self, size: int):
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
            "C:\\Windows\\Fonts\\arial.ttf",
            "C:\\Windows\\Fonts\\arialbd.ttf",
        ]
        for path in font_paths:
            if os.path.exists(path):
                try:
                    return ImageFont.truetype(path, size)
                except Exception:
                    continue
        return ImageFont.load_default()

    async def _get_all_usernames(self, user_id) -> str:
        usernames = []
        try:
            full_user = await self._client.get_entity(user_id)
            if getattr(full_user, "username", None):
                usernames.append(f"@{full_user.username}")

            if hasattr(full_user, "usernames") and full_user.usernames:
                for u in full_user.usernames:
                    uname = f"@{u.username}"
                    if uname not in usernames:
                        usernames.append(
                            f"{uname} (NFT)" if getattr(u, "active", False) else uname
                        )
        except Exception:
            pass

        return ", ".join(usernames) if usernames else "отсутствует"

    def _get_name(self, entity) -> str:
        return (
            getattr(entity, "first_name", None)
            or getattr(entity, "title", None)
            or "unknown"
        )

    async def _get_reply_entity(self, message: Message):
        reply = await message.get_reply_message()
        if not reply:
            return None
        sender = reply.sender
        if sender is None and getattr(reply, "sender_id", None):
            try:
                sender = await self._client.get_entity(reply.sender_id)
            except Exception:
                sender = None
        return sender

    @loader.command(
        ru_doc="— максимальный текстовый пробив (reply)",
        only_reply=True,
    )
    async def osint(self, message: Message):
        user = await self._get_reply_entity(message)
        if not user:
            await utils.answer(message, "не удалось получить объект из реплая")
            return

        user_id = user.id
        first_name = self._get_name(user)

        stages = [
            "📡 `[1/10]` <i>[█░░░░░░░░░] 10% | подключение к серверам главного управления мвд...</i>",
            "🌐 `[2/10]` <i>[██░░░░░░░░] 20% | сбор метаданных telegram-сессии и ip-узлов...</i>",
            "🔍 `[3/10]` <i>[███░░░░░░░] 30% | поиск юзернеймов в реестре fragment & nft...</i>",
            "💳 `[4/10]` <i>[████░░░░░░] 40% | выгрузка транзакций сбер, т-банк и юmoney...</i>",
            "🚘 `[5/10]` <i>[█████░░░░░] 50% | запрос к бд гибдд (штрафы, записи камерам поток)...</i>",
            "📱 `[6/10]` <i>[██████░░░░] 60% | анализ выписок сотовых операторов (мтс/мегафон)...</i>",
            "🔐 `[7/10]` <i>[███████░░░] 70% | деанонимизация паролей из слива яндекс.еды...</i>",
            "✈️ `[8/10]` <i>[████████░░] 80% | сканирование броней авиабилетов (система магистраль)...</i>",
            "🩸 `[9/10]` <i>[█████████░] 90% | проверка базы медицинских карт и биометрии...</i>",
            "⚙️ `[10/10]` <i>[██████████] 100% | генерация итогового засекреченного файла...</i>",
        ]

        for stage in stages:
            await utils.answer(message, stage)
            await asyncio.sleep(self.config["edit_delay"])

        all_usernames = await self._get_all_usernames(user_id)
        is_premium = "да" if getattr(user, "premium", False) else "нет"

        passport = f"{random.randint(10,99)}{random.randint(10,99)} №{random.randint(100000,999999)}"
        snils = f"{random.randint(100,999)}-{random.randint(100,999)}-{random.randint(100,999)} {random.randint(10,99)}"
        inn = f"{random.randint(770000000000,779999999999)}"
        car = (
            f"{random.choice(['а','в','е','к','м','н','о','р','с','т','у','х'])}"
            f"{random.randint(100,999)}"
            f"{random.choice(['а','в','е','к','м','н','о','р','с','т','у','х'])}"
            f"{random.choice(['а','в','е','к','м','н','о','р','с','т','у','х'])} "
            f"{random.randint(11,199)} rus"
        )
        vin = f"xta{random.randint(10000000000,99999999999)}"
        mac = ":".join([f"{random.randint(0, 255):02x}" for _ in range(6)]).upper()
        uname = getattr(user, "username", None) or "user"

        rofl_1 = random.choice([
            "заказывал лапшу в 03:40 ночи и плакал над чеком",
            "проиграл депозит в казино на три рубля и оформил кредит на автомойку",
            "пытался зайти в админку через 12345 и получил бан по железу",
            "купил курс успешного успеха у бота в комментариях",
            "три часа спорил с автоответчиком банка",
            "перепутал рабочий чат с перепиской про анализы",
            "скачал читы на калькулятор и словил трояна",
            "сохранил пароль от почты в заметках под именем мама_не_трогай",
            "застрял на кассе самообслуживания с пятью пакетами",
            "попытался оплатить проездной картинкой qr-кода",
            "выиграл спор сам с собой в голосовых",
            "сделал репост фейкового розыгрыша айфона 3gs",
        ])

        rofl_2 = random.choice([
            "состоит в 14 закрытых чатах любителей паинта",
            "топ-1 по проигранным дуэлям со стикерами",
            "забанен в боте прогнозов погоды за агрессию",
            "помечан как ненадежный даже в спам-фильтре",
            "регулярно гуглит как поменять имя в паспорте за 5 минут",
            "в черном списке у курьеров местного района",
            "оставил отзыв одной звездой на воздух",
            "пытался задонатить в роблокс бонусами спасибо",
            "имеет почетный статус главный терпила треда",
            "взял рассрочку на шаурму до следующего десятилетия",
            "забыл пароль от аккаунта с нулем часов",
            "просил у бота скидку на бесплатные стикеры",
        ])

        rofl_3 = random.choice([
            "задержка ответа на рофлы: 48 часов",
            "уровень самооценки: отрицательный баланс",
            "индекс кринжа: критический",
            "репутация в чате: ниже плинтуса",
            "вероятность слиться с созвона: 99.4%",
            "статус подписки на удачу: истекла",
            "рейтинг доверия у мамы: на проверке",
            "активность в спорах: 100% капс, 0% аргументов",
            "количество выигранных капч: с трудом одна",
            "архив голосовых: 400 минут тяжелого дыхания",
        ])

        def mono_block(text: str) -> str:
            return f"<blockquote><code>{text}</code></blockquote>"

        b1 = mono_block(
            f"1. персональные данные\n"
            f"├ фио: {fake.name()}\n"
            f"├ дата рождения: {fake.date_of_birth(minimum_age=16, maximum_age=45).strftime('%d.%m.%Y')}\n"
            f"├ паспорт рф: {passport}\n"
            f"├ снилс: {snils}\n"
            f"├ инн: {inn}\n"
            f"└ мобильный: {fake.phone_number()} ({random.choice(['мтс', 'билайн', 'мегафон'])})"
        )

        b2 = mono_block(
            f"2. транспорт и гибдд\n"
            f"├ модель: {random.choice(['ваз 2107', 'hyundai solaris', 'kia rio', 'lada priora'])}\n"
            f"├ гос. знак: {car}\n"
            f"├ vin-код: {vin}\n"
            f"└ штрафы: {random.randint(1, 14)} неоплач. ({random.randint(500, 15000)} руб.)"
        )

        b3 = mono_block(
            f"3. сетевой след\n"
            f"├ ip-адрес: {fake.ipv4()} ({random.choice(['ростелеком', 'дом.ру', 'tns'])})\n"
            f"├ mac-адрес: {mac}\n"
            f"├ прописка: {fake.address().replace(chr(10), ', ')}\n"
            f"└ устройство: {random.choice(['xiaomi redmi note 10', 'iphone 11', 'samsung galaxy a52'])}"
        )

        b4 = mono_block(
            f"4. финансы и утечки\n"
            f"├ карта 1: т-банк 2200 **** **** {random.randint(1000,9999)}\n"
            f"├ карта 2: сбер 4276 **** **** {random.randint(1000,9999)} ({random.randint(-500, 1500)}р)\n"
            f"├ email: {uname}_{random.randint(10,99)}@{random.choice(['yandex.ru', 'mail.ru'])}\n"
            f"└ пароль: {fake.password(length=10)}"
        )

        b5 = mono_block(
            f"5. соцсети и игры\n"
            f"├ steam id: 76561198{random.randint(10000000,99999999)} ({random.randint(10, 500)} ч. в cs2)\n"
            f"├ vk id: id{random.randint(10000000,99999999)}\n"
            f"└ discord: user_{random.randint(1000,9999)}"
        )

        b6 = mono_block(
            f"6. компромат\n"
            f"├ запись #1: {rofl_1}\n"
            f"├ запись #2: {rofl_2}\n"
            f"├ метрика: {rofl_3}\n"
            f"└ premium: {is_premium}"
        )

        report = (
            f"<b>досье объекта:</b> <a href='tg://user?id={user_id}'>{first_name}</a>\n"
            f"<b>id:</b> <code>{user_id}</code> | <b>юзернеймы:</b> {all_usernames}\n\n"
            f"{b1}\n{b2}\n{b3}\n{b4}\n{b5}\n{b6}"
        )

        await utils.answer(message, report)

    @loader.command(
        ru_doc="— генерация фото-карточки досье (reply)",
        only_reply=True,
    )
    async def doxcard(self, message: Message):
        user = await self._get_reply_entity(message)
        if not user:
            await utils.answer(message, "не удалось получить объект из реплая")
            return

        user_id = user.id
        first_name = self._get_name(user)

        await utils.answer(message, "<i>скачивание профиля и рендеринг карточки...</i>")
        await asyncio.sleep(self.config["edit_delay"])

        avatar_bytes = await self._client.download_profile_photo(user_id, bytes)
        if avatar_bytes:
            avatar_img = Image.open(io.BytesIO(avatar_bytes)).convert("RGBA")
        else:
            avatar_img = Image.new("RGBA", (300, 300), (35, 40, 55, 255))
        avatar_img = avatar_img.resize((250, 250))

        w, h = 1200, 750
        card = None
        custom_url = self.config["custom_bg_url"].strip()

        if custom_url:
            timeout = aiohttp.ClientTimeout(total=5)
            try:
                async with aiohttp.ClientSession(timeout=timeout) as session:
                    async with session.get(custom_url) as resp:
                        if resp.status == 200:
                            content = await resp.read()
                            card = (
                                Image.open(io.BytesIO(content))
                                .convert("RGBA")
                                .resize((w, h))
                            )
            except Exception:
                card = None

        if not card:
            card = Image.new("RGBA", (w, h), (10, 13, 20, 255))

        draw = ImageDraw.Draw(card)
        draw.rectangle([15, 15, w - 15, h - 15], outline=(0, 200, 255, 255), width=2)
        card.paste(avatar_img, (40, 50))
        draw.rectangle([40, 50, 290, 300], outline=(0, 212, 255, 255), width=2)

        for x in range(40, 290, random.choice([3, 5, 8])):
            draw.line(
                [(x, 320), (x, 370)],
                fill=(220, 230, 240, 255),
                width=random.choice([1, 2, 3]),
            )

        font_main = self._get_font(20)
        font_header = self._get_font(28)
        font_watermark = self._get_font(100)

        all_usernames = await self._get_all_usernames(user_id)
        passport = f"{random.randint(10,99)}{random.randint(10,99)} {random.randint(100000,999999)}"
        car = (
            f"{random.choice(['А','В','Е'])}{random.randint(100,999)}"
            f"{random.choice(['А','В'])}{random.choice(['К','М'])} "
            f"{random.randint(11,199)}RUS"
        )
        fake_card = fake.credit_card_number(card_type="visa")

        draw.text(
            (330, 40),
            f"TARGET DOSSIER: {first_name.upper()}",
            fill=(0, 212, 255, 255),
            font=font_header,
        )
        draw.line([(330, 78), (1150, 78)], fill=(0, 180, 216, 255), width=2)

        lines = [
            f"TELEGRAM ID : {user_id}",
            f"USERNAMES   : {all_usernames[:35]}",
            f"PASSPORT RU : {passport}",
            f"PHONE LEAK  : {fake.phone_number()}",
            f"LOCATION    : {fake.city()} ({fake.street_name()})",
            f"AUTO REG    : {car}",
            f"BANK CARD   : VISA {fake_card[:4]} **** {fake_card[-4:]}",
            f"JOB TITLE   : {fake.job()[:32]}",
            f"IP ADDRESS  : {fake.ipv4()}",
            "--------------------------------------------------",
            "PSYCHE STATE: [████░░░░░░] UNSTABLE",
            "THREAT LEVEL: [████████░░] 80% (CLASS B)",
        ]

        y_offset = 95
        for line in lines:
            draw.text((330, y_offset), line, fill=(220, 230, 245, 255), font=font_main)
            y_offset += 36

        watermark_layer = Image.new("RGBA", card.size, (0, 0, 0, 0))
        wm_draw = ImageDraw.Draw(watermark_layer)

        margin = 40
        rect_x1, rect_y1 = margin, 200
        rect_x2, rect_y2 = w - margin, 380

        wm_draw.rectangle(
            [rect_x1, rect_y1, rect_x2, rect_y2],
            outline=(255, 0, 0, 220),
            width=4,
        )

        text = "ВЫЕБАН"
        bbox = wm_draw.textbbox((0, 0), text, font=font_watermark)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
        text_x = rect_x1 + (rect_x2 - rect_x1 - text_w) // 2
        text_y = rect_y1 + (rect_y2 - rect_y1 - text_h) // 2 - 10

        wm_draw.text((text_x, text_y), text, fill=(255, 0, 0, 230), font=font_watermark)
        watermark_layer = watermark_layer.rotate(-12, expand=False, center=(w / 2, h / 2))
        card = Image.alpha_composite(card, watermark_layer)

        output = io.BytesIO()
        output.name = "dossier.png"
        card.save(output, "PNG")
        output.seek(0)

        await utils.answer(
            message,
            response=output,
            caption=f"досье на <a href='tg://user?id={user_id}'>{first_name}</a>",
        )
