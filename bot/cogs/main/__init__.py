from .cog import Main

async def setup(bot):
    await bot.add_cog(Main(bot))