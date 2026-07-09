from core.services.conversion import ConvertService


async def get_convert_service() -> ConvertService:
    return ConvertService()
