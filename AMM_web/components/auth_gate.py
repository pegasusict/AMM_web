import reflex as rx
from ..auth_state import AuthState
from .. import routes

def auth_gate(content: rx.Component) -> rx.Component:
    """Gate content behind authentication."""
    return rx.cond(
        AuthState.is_authenticated,
        content,
        rx.center(
            rx.vstack(
                rx.text("Please sign in to continue."),
                rx.link("Login", href=routes.LOGIN_ROUTE),
                spacing="3",
            ),
            padding="4em 0",
        ),
    )
