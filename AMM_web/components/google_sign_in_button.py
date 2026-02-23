import reflex as rx
from pathlib import Path
import os


def _read_env_value(key: str) -> str:
    """Read a config value from process env, with .env fallback."""
    value = os.getenv(key, "")
    if value:
        return value
    env_path = Path(".env")
    if not env_path.exists():
        return ""
    for line in env_path.read_text(encoding="utf-8").splitlines():
        entry = line.strip()
        if not entry or entry.startswith("#") or "=" not in entry:
            continue
        name, raw = entry.split("=", 1)
        if name.strip() == key:
            return raw.strip().strip("'\"")
    return ""

def google_sign_in_button(
    client_id: str | None = None,
    button_id: str = "google_signin_button",
    submit_button_id: str = "google_signin_submit",
) -> rx.Component:
    """Reusable Google Sign-In button using GIS."""
    client_id = client_id or _read_env_value("AMM_GOOGLE_CLIENT_ID")
    return rx.box(
        rx.box(id=button_id),
        rx.script(
            """
            window.addEventListener("google_id_token", (e) => {
              const token = e.detail;
              window.__amm_google_id_token = token;
              const submitButton = document.getElementById("%s");
              if (submitButton) {
                submitButton.click();
              }
            });
            """
            % submit_button_id
        ),
        rx.script(
            f"""
            (function initGoogle() {{
              if (!window.google || !google.accounts || !google.accounts.id) {{
                setTimeout(initGoogle, 50);
                return;
              }}
              google.accounts.id.initialize({{
                client_id: "{client_id}",
                callback: (response) => {{
                  window.dispatchEvent(new CustomEvent("google_id_token", {{
                    detail: response.credential
                  }}));
                }},
              }});
              const container = document.getElementById("{button_id}");
              if (container) {{
                google.accounts.id.renderButton(container, {{
                  theme: "outline",
                  size: "large",
                  shape: "pill",
                }});
              }}
              window.amm_google_prompt = function () {{
                google.accounts.id.prompt();
              }};
            }})();
            """
        ),
        rx.script(
            src="https://accounts.google.com/gsi/client",
            async_=True,
            defer=True,
        ),
    )

