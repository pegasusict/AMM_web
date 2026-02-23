import reflex as rx
from ..state.server_state import ServerState


def server_status_banner() -> rx.Component:
    return rx.cond(
        ServerState.server_ok == True,
        rx.box(
            rx.text(ServerState.server_message, color="#14532D", size="2"),
            background="#DCFCE7",
            border="1px solid #86EFAC",
            border_radius="8px",
            padding="0.5em 0.75em",
            width="100%",
        ),
        rx.cond(
            ServerState.server_ok == False,
            rx.box(
                rx.text(ServerState.server_message, color="#7F1D1D", size="2"),
                background="#FEE2E2",
                border="1px solid #FCA5A5",
                border_radius="8px",
                padding="0.5em 0.75em",
                width="100%",
            ),
            rx.box(
                rx.text(ServerState.server_message, color="#78350F", size="2"),
                background="#FEF3C7",
                border="1px solid #FCD34D",
                border_radius="8px",
                padding="0.5em 0.75em",
                width="100%",
            ),
        ),
    )
