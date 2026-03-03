from typing import Sequence

from dishka import Provider

from text_realtime_example.entrypoint.ioc.adapters import AdaptersProvider


def get_providers() -> Sequence[Provider]:
    return [
        AdaptersProvider(),
    ]
