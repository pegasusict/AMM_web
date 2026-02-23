import reflex as rx
import datetime
from .. import routes


def footer() -> rx.Component:
    """Footer for the webpage

    Returns:
        rx.Component: Footer component
    """
    return rx.box(
        rx.hstack(
            rx.text(f"© 2002-{datetime.now().year} Pegasus ICT"),
            rx.link("Privacy Policy", href=routes.PRIVACY_ROUTE),
            rx.link("Terms of Service", href=routes.TERMS_ROUTE),
            justify="end",
            spacing="5",
        ),
        padding="1em",
        width="100%",
    )
