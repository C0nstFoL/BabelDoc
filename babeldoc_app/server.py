"""Application construction and HTTP server startup."""

import os

from .runtime import require_runtime


def create_app():
    """Create the ASGI app."""
    require_runtime()
    import gradio as gr
    from fastapi import FastAPI

    from .ui.app import build_ui

    return gr.mount_gradio_app(FastAPI(), build_ui(), path="/")


def main():
    if os.environ.get("AUTH_ENABLED", "").strip().lower() in {"1", "true", "yes", "on"}:
        raise SystemExit(
            "This deployment still requires legacy application login. "
            "Verify gateway authentication and recreate the service with the updated configuration."
        )
    require_runtime()
    from .ui.app import build_ui

    build_ui().launch(
        server_name=os.environ.get("BABELDOC_HOST", "127.0.0.1"),
        server_port=int(os.environ.get("PORT", 7865)),
        show_error=True,
    )
