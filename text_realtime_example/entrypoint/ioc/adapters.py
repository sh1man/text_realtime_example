from dishka import Provider, Scope, provide

from text_realtime_example.presentation.connections.ws_connection_manager import WsConnectionManager


class AdaptersProvider(Provider):
    scope = Scope.APP

    ws_connection_manager = provide(WsConnectionManager)
