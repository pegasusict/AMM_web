import reflex as rx
from ..auth_state import AuthState

def player_bar() -> rx.Component:
    """Lightweight player UI shown to authenticated users."""
    return rx.box(
        rx.hstack(
            rx.icon("music", size=20),
            rx.text("Now Playing", weight="medium"),
            rx.spacer(),
            rx.button(rx.icon("skip-back"), size="2", variant="ghost"),
            rx.button(rx.icon("play"), size="2", variant="solid"),
            rx.button(rx.icon("skip-forward"), size="2", variant="ghost"),
            spacing="3",
            align_items="center",
            width="100%",
        ),
        padding="0.75em 1em",
        border_top="1px solid #E2E8F0",
        width="100%",
    )


def player_shell(content: rx.Component) -> rx.Component:
    """Wrap content with the player bar when authenticated."""
    return rx.vstack(
        content,
        rx.cond(AuthState.is_authenticated, player_bar(), rx.fragment()),
        spacing="0",
        width="100%",
    )
