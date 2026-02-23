import os

import reflex as rx

config = rx.Config(
    app_name="AMM_web",
    state_auto_setters=True,
    disable_plugins=["reflex.plugins.sitemap.SitemapPlugin"],
    api_url=os.getenv("AMM_WEB_API_URL", "http://localhost:3000"),
    deploy_url=os.getenv("AMM_WEB_DEPLOY_URL", "http://localhost:3000"),
)
