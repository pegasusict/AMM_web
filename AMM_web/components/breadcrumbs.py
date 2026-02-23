import reflex as rx

def breadcrumbs(*items: tuple[str, str]):
    return rx.hstack(
        *[
            rx.link(label, href=href)
            if href
            else rx.text(label, weight="medium")
            for label, href in items
        ],
        spacing="2",
    )
