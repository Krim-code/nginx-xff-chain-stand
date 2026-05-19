from collections.abc import Mapping

from .schemas import ForwardedForNode, HeaderView


class ForwardedForParser:

    def parse(self, raw_header: str | None) -> list[ForwardedForNode]:
        if not raw_header:
            return []

        nodes: list[ForwardedForNode] = []

        for index, ip in enumerate(raw_header.split(","), start=1):
            normalized_ip = ip.strip()

            if not normalized_ip:
                continue

            nodes.append(
                ForwardedForNode(
                    index=index,
                    ip=normalized_ip,
                )
            )

        return nodes


class HeaderSanitizer:

    IMPORTANT_HEADERS = {
        "host",
        "x-forwarded-for",
        "x-real-ip",
        "x-forwarded-host",
        "x-forwarded-proto",
        "user-agent",
    }

    def collect(self, headers: Mapping[str, str]) -> list[HeaderView]:
        result: list[HeaderView] = []

        for name, value in headers.items():
            lower_name = name.lower()

            if lower_name in self.IMPORTANT_HEADERS:
                result.append(
                    HeaderView(
                        name=name,
                        value=value,
                    )
                )

        return sorted(result, key=lambda item: item.name.lower())


class RequestDebugService:
    def __init__(
        self,
        forwarded_for_parser: ForwardedForParser,
        header_sanitizer: HeaderSanitizer,
    ) -> None:
        self.forwarded_for_parser = forwarded_for_parser
        self.header_sanitizer = header_sanitizer

    def parse_x_forwarded_for(self, raw_header: str | None) -> list[ForwardedForNode]:
        return self.forwarded_for_parser.parse(raw_header)

    def collect_headers(self, headers: Mapping[str, str]) -> list[HeaderView]:
        return self.header_sanitizer.collect(headers)