from typing import Annotated

from fastapi import APIRouter, Depends

from core.schemas.convert import ConvertInDto, ConvertOutDto
from core.services.conversion import ConvertService
from depends.services import get_convert_service

router = APIRouter(tags=["Convert"])


@router.post("/convert")
async def convert_node(
    convert_data: ConvertInDto,
    convert_service: Annotated[ConvertService, Depends(get_convert_service)],
) -> ConvertOutDto:
    return convert_service.convert(convert_data=convert_data)
