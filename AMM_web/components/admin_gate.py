import reflex as rx
from ..auth_state import AuthState
from .. import routes


def admin_gate(content: rx.Component) -> rx.Component:
    """Gate content behind admin access."""
    return rx.cond(
        AuthState.is_authenticated,
        rx.cond(
            AuthState.is_admin,
            content,
            rx.center(
                rx.vstack(
                    rx.text("You do not have permission to view this page."),
                    rx.link("Go to Dashboard", href=routes.DASHBOARD_ROUTE),
                    spacing="3",
                ),
                padding="4em 0",
            ),
        ),
        rx.center(
            rx.vstack(
                rx.text("Please sign in to continue."),
                rx.link("Login", href=routes.LOGIN_ROUTE),
                spacing="3",
            ),
            padding="4em 0",
        ),
    )