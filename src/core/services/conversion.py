from core.exceptions import ClientError
from core.schemas.convert import ConvertInDto, ConvertOutDto
from core.services.parsers import parse_node
from core.services.renderers import render_json, render_yaml


class ConvertService:
    def convert(self, *, convert_data: ConvertInDto) -> ConvertOutDto:
        out_type = convert_data.out_type or "yaml"
        if out_type not in {"yaml", "json"}:
            raise ClientError("Invalid output type")

        node = parse_node(convert_data.raw, name=convert_data.name)
        renderer = render_json if out_type == "json" else render_yaml
        return ConvertOutDto(protocol=node.protocol, result=renderer(node))
