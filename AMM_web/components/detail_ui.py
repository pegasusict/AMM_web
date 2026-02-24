import reflex as rx

def detail_container(*children, **props):
    return rx.box(
        *children,
        border="1px solid",
        border_color="detail_border",
        border_radius="detail",
        padding="detail",
        width="100%",
        **props,
    )