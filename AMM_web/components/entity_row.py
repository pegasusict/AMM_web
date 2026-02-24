import reflex as rx

CARD_BORDER = "1px solid #E2E8F0"

def entity_row(
    *,
    entity_id: rx.Var,
    title: rx.Var,
    route_prefix: str,
):
    return rx.box(
        rx.hstack(
            rx.text(
                "#",
                entity_id.to(str),
                "  ",
                title,
                weight="medium",
            ),
            rx.spacer(),
            rx.button(
                "View",
                size="2",
                variant="outline",
                on_click=rx.redirect(
                    "/" + route_prefix + "/" + entity_id.to_string()
                ),
                is_disabled=rx.cond(entity_id, False, True),
            ),
            spacing="3",
            align_items="center",
            width="100%",
        ),
        border="1px solid",
        border_color="detail_border",
        border_radius="detail",
        padding="detail",
        width="100%",
    )
