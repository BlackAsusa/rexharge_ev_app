from __future__ import annotations

import os
from typing import Any, Dict

import gradio as gr

from python_app.inference import estimate_for_ui


def _dashboard_action(action: str) -> str:
    return f"**{action}** is not implemented yet in the Dart app either (it was TODO)."


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="Recharge x eSum (Python)") as demo:
        gr.Markdown("# Recharge x eSum\nPython/Colab UI (Gradio)")

        with gr.Tabs():
            with gr.Tab("Home"):
                with gr.Row():
                    with gr.Column(scale=3):
                        gr.Markdown("### Welcome back,")
                        user_name = gr.Textbox(value="Alex", label="Name")
                    with gr.Column(scale=1):
                        gr.Markdown("### Profile")
                        gr.Markdown("(Avatar not implemented in this Python port)")

                gr.Markdown("## Start New Estimation\nUpload roof image for analysis")

                with gr.Row():
                    roof_image = gr.Image(label="Roof image", type="pil")
                    with gr.Column():
                        run_btn = gr.Button("Start New Estimation", variant="primary")
                        annotated_image = gr.Image(label="Annotated output", type="pil")

                result_json = gr.JSON(label="Model output")

                run_btn.click(
                    fn=estimate_for_ui,
                    inputs=[roof_image],
                    outputs=[annotated_image, result_json],
                )

                gr.Markdown("## Dashboard")
                with gr.Row():
                    history_btn = gr.Button("History")
                    tips_btn = gr.Button("Solar Tips")
                    weather_btn = gr.Button("Weather")
                    settings_btn = gr.Button("Settings")

                dashboard_msg = gr.Markdown("")
                history_btn.click(lambda: _dashboard_action("History"), outputs=dashboard_msg)
                tips_btn.click(lambda: _dashboard_action("Solar Tips"), outputs=dashboard_msg)
                weather_btn.click(lambda: _dashboard_action("Weather"), outputs=dashboard_msg)
                settings_btn.click(lambda: _dashboard_action("Settings"), outputs=dashboard_msg)

            with gr.Tab("Analytics"):
                gr.Markdown("# Analytics\nTODO: Add analytics view when you define metrics.")

            with gr.Tab("Profile"):
                gr.Markdown(
                    "# Profile\n"
                    "This is a placeholder page.\n\n"
                    "- Change your name in the Home tab textbox\n"
                    "- Add profile fields as needed"
                )

    return demo


if __name__ == "__main__":
    demo = build_demo()

    # For Colab, `share=True` is often the easiest way to access the UI.
    share = os.getenv("GRADIO_SHARE", "true").lower() in {"1", "true", "yes"}
    server_name = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    server_port = int(os.getenv("GRADIO_SERVER_PORT", "7860"))

    demo.launch(share=share, server_name=server_name, server_port=server_port)
