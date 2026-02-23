import reflex as rx

from AMM_web.auth_state import AuthState
from AMM_web.components import footer, navbar

def detail_shell(title: str, body: rx.Component):
    return rx.cond(
        AuthState.is_authenticated,
        rx.vstack(
            navbar(),
            rx.heading(title, size="7"),
            body,
            footer(),
            spacing="4",
        ),
        rx.vstack(
            navbar(),
            rx.text("Please log in to view this page."),
            footer(),
            spacing="4",
        ),
    )