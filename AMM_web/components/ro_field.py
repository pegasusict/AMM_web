import reflex as rx


def ro_field(label: str, value: rx.Var) -> rx.Component:
    return rx.vstack(
        rx.text(label, size="2", color="gray"),
        rx.input(value=value, is_read_only=True),
        spacing="1",
        width="100%",
        align_items="start",
    )