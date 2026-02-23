import reflex as rx
from .. import routes
from ..auth_state import AuthState
from . import server_status_banner


def navbar_logo() -> rx.Component:
    """Navbar logo element"""
    return rx.image(
        src="/logo.png",
        width="2.25em",
        height="auto",
        border_radius="25%",
    )


def navbar_title() -> rx.Component:
    """Navbar title element"""
    return rx.heading("AMM", size="7", weight="bold")


def navbar_link(text: str, url: str) -> rx.Component:
    """Navbar link element"""
    return rx.link(rx.text(text, size="4", weight="medium"), href=url)


def navbar() -> rx.Component:
    """Navigation bar for anonymous visitors

    Returns:
        rx.Component: Navbar component
    """
    return rx.box(
        rx.vstack(
            rx.desktop_only(
                rx.hstack(
                    rx.hstack(
                        navbar_logo(),
                        navbar_title(),
                        align_items="center",
                    ),
                    rx.hstack(
                        navbar_link("Home", routes.HOME_ROUTE),
                        navbar_link("About", routes.ABOUT_ROUTE),
                        navbar_link("Contact", routes.CONTACT_ROUTE),
                        rx.cond(
                            AuthState.is_authenticated,
                            rx.link("Dashboard", href=routes.DASHBOARD_ROUTE),
                            rx.fragment(),
                        ),
                        rx.cond(
                            AuthState.is_authenticated,
                            rx.link("Search", href=routes.SEARCH_ROUTE),
                            rx.fragment(),
                        ),
                        navbar_link("Privacy Policy", routes.PRIVACY_ROUTE),
                        navbar_link("Terms of Service", routes.TERMS_ROUTE),
                        rx.cond(
                            AuthState.is_admin,
                            navbar_link("Admin", routes.ADMIN_USERS_ROUTE),
                            rx.fragment(),
                        ),
                        rx.cond(
                            AuthState.is_authenticated,
                            rx.fragment(),
                            navbar_link("Login", routes.LOGIN_ROUTE),
                        ),
                        rx.cond(                            AuthState.is_authenticated,
                            rx.fragment(),
                            navbar_link("Sign Up", routes.SIGNUP_ROUTE),
                        ),
                        justify="end",
                        spacing="5",
                    ),
                    justify="between",
                    align_items="center",
                ),
            ),
            rx.mobile_and_tablet(
                rx.hstack(
                    rx.hstack(
                        navbar_logo(),
                        navbar_title(),
                        align_items="center",
                    ),
                    rx.menu.root(
                        rx.menu.trigger(rx.icon("menu", size=30)),
                        rx.menu.content(
                            rx.menu.item("Home"),
                            rx.menu.item("About"),
                            rx.menu.item("Contact"),
                            rx.cond(
                                AuthState.is_authenticated,
                                rx.link("Dashboard", href=routes.DASHBOARD_ROUTE),
                            rx.fragment(),
                            ),
                        
                            rx.cond(
                                AuthState.is_authenticated,
                                rx.link("Search", href=routes.SEARCH_ROUTE),
                                rx.fragment(),
                            ),
                            rx.menu.item(
                                "Privacy Policy",
                                href=routes.PRIVACY_ROUTE,
                                as_="a",
                            ),
                            rx.menu.item(
                                "Terms of Service",
                                href=routes.TERMS_ROUTE,
                                as_="a",
                            ),
                            rx.cond(
                                AuthState.is_admin,
                                rx.link("Admin", href=routes.ADMIN_USERS_ROUTE),
                                rx.fragment(),
                            ),
                            rx.cond(
                                AuthState.is_authenticated,
                                rx.fragment(),
                                rx.link("Login", href=routes.LOGIN_ROUTE),
                            ),
                            rx.cond(
                                AuthState.is_authenticated,
                                rx.fragment(),
                                rx.link("Signup", href=routes.SIGNUP_ROUTE),
                            ),
                        ),
                        justify="end",
                    ),
                    justify="between",
                    align_items="center",
                ),
            ),
            server_status_banner(),
            spacing="2",
            width="100%",
        ),
        padding="1em",
        width="100%",
    )
