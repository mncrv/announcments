import aiohttp

async def dowload_image_bytes(image_url: str) -> bytes:
    async with aiohttp.ClientSession() as session:
        async with session.get(image_url) as resp:
            if resp.status == 200:
                return await resp.read()
            raise ValueError(f"Ошибка загрузки: {resp.status}")