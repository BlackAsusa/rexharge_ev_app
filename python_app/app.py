from __future__ import annotations

import os
import time
from typing import Tuple
from PIL import Image

import gradio as gr

# If you want to use the real inference later, you can import it here:
# from python_app.inference import estimate_for_ui

def analyze_rooftop(image: Image.Image | None) -> Tuple[Image.Image | None, str, str, str]:
    """
    Simulates the ML model returning an annotated image and some dummy financial data.
    """
    if image is None:
        return None, "-", "-", "-"
        
    # Simulate processing time for the loading spinner
    time.sleep(2)
    
    # In a real app, you would pass the image to your model here.
    # For now, we just return the original image as the "annotated" one,
    # and some dummy metrics.
    annotated_image = image.copy()
    
    savings = "RM 1,250.00"
    co2 = "2.5 Tons"
    panels = "12 Panels"
    
    return annotated_image, savings, co2, panels

def _dashboard_action(action: str) -> str:
    return f"**{action}** functionality coming soon."

# Custom CSS to constrain width, center the content, and style the sticky navbar
css = """
.center-container {
    max-width: 1000px !important;
    margin: 0 auto !important;
    padding-top: 20px;
}
.sticky-nav {
    position: sticky !important;
    top: 0 !important;
    z-index: 999 !important;
    background-color: var(--background-fill-secondary) !important;
    border-bottom: 1px solid var(--border-color-primary) !important;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1) !important;
    padding: 10px 20px !important;
    align-items: center !important;
    margin: 0 !important;
    width: 100% !important;
}
.nav-title {
    font-size: 1.5em;
    font-weight: bold;
    color: #fbbf24;
    margin: 0;
    line-height: 1.5;
}
.profile-btn {
    font-size: 1.1em !important;
    font-weight: 600 !important;
}
"""

def build_demo() -> gr.Blocks:
    # Use a theme with amber/gold accents. 
    theme = gr.themes.Soft(
        primary_hue="amber",
        neutral_hue="slate",
    )

    # Adding a script to default to dark mode if possible (for Gradio 4+)
    js_dark_mode = """
    function refresh() {
        const url = new URL(window.location);
        if (url.searchParams.get('__theme') !== 'dark') {
            url.searchParams.set('__theme', 'dark');
            window.location.href = url.href;
        }
    }
    """

    with gr.Blocks(title="Solar x eSum: AI Rooftop Optimizer", theme=theme, css=css, js=js_dark_mode) as demo:
        
        # Sticky Top Navigation Bar
        with gr.Row(elem_classes="sticky-nav"):
            with gr.Column(scale=1, min_width=150):
                gr.Markdown("<div class='nav-title'>☀️ Solar x eSum</div>")
            
            with gr.Column(scale=2, min_width=300):
                with gr.Row():
                    nav_home_btn = gr.Button("Home", size="sm")
                    nav_analytics_btn = gr.Button("Analytics", size="sm")
            
            with gr.Column(scale=1, min_width=150):
                # Using a button for the profile to make it clickable
                nav_profile_btn = gr.Button("Alex 👤", size="sm", elem_classes="profile-btn")

        # --- PAGE 1: HOME ---
        with gr.Column(elem_classes="center-container", visible=True) as page_home:
            # Header
            gr.Markdown(
                "<p style='text-align: center; font-size: 1.2em; color: #9ca3af;'>Upload your rooftop image to estimate solar potential, cost savings, and environmental impact.</p>"
            )
            
            # Upload Section (Hero)
            with gr.Row():
                roof_image = gr.Image(label="Upload Rooftop Image", type="pil", height=400)
            
            with gr.Row():
                analyze_btn = gr.Button("Analyze Rooftop", variant="primary", size="lg")
            
            gr.HTML("<hr style='margin-top: 30px; margin-bottom: 30px; border-color: #374151;'/>")
            
            # Results Section Side-by-Side
            gr.Markdown("### Analysis Results")
            with gr.Row():
                # Left Column: Annotated Image
                with gr.Column(scale=1):
                    annotated_image = gr.Image(label="Annotated Image (Panel Placement)", type="pil", interactive=False)
                
                # Right Column: Financial Dashboard
                with gr.Column(scale=1):
                    gr.Markdown("#### Financial & Environmental Impact")
                    with gr.Group():
                        savings_out = gr.Textbox(label="Estimated Annual Savings (RM)", interactive=False)
                        co2_out = gr.Textbox(label="CO2 Offset", interactive=False)
                        panels_out = gr.Textbox(label="Recommended Panel Count", interactive=False)
            
            # Connect the button to the function
            analyze_btn.click(
                fn=analyze_rooftop,
                inputs=[roof_image],
                outputs=[annotated_image, savings_out, co2_out, panels_out],
                show_progress=True
            )
            
        # --- PAGE 2: ANALYTICS ---
        with gr.Column(elem_classes="center-container", visible=False) as page_analytics:
            gr.Markdown("### Analytics Dashboard")
            gr.Markdown("Detailed analytics and reports will be displayed here.")

        # --- PAGE 3: PROFILE / DASHBOARD ---
        with gr.Column(elem_classes="center-container", visible=False) as page_profile:
            gr.Markdown("### User Settings & Dashboard")
            
            # 2x2 Grid using Rows and Columns
            with gr.Row():
                with gr.Column(scale=1):
                    history_btn = gr.Button("📜 History", variant="primary")
                    tips_btn = gr.Button("💡 Solar Tips", variant="primary")
                with gr.Column(scale=1):
                    weather_btn = gr.Button("🌤 Weather", variant="primary")
                    settings_btn = gr.Button("⚙ Settings", variant="primary")

            dashboard_msg = gr.Markdown("")
            
            # Wiring up dashboard buttons
            history_btn.click(lambda: _dashboard_action("History"), outputs=dashboard_msg)
            tips_btn.click(lambda: _dashboard_action("Solar Tips"), outputs=dashboard_msg)
            weather_btn.click(lambda: _dashboard_action("Weather"), outputs=dashboard_msg)
            settings_btn.click(lambda: _dashboard_action("Settings"), outputs=dashboard_msg)

        # --- NAVIGATION WIRING ---
        def show_home():
            return gr.update(visible=True), gr.update(visible=False), gr.update(visible=False)
            
        def show_analytics():
            return gr.update(visible=False), gr.update(visible=True), gr.update(visible=False)
            
        def show_profile():
            return gr.update(visible=False), gr.update(visible=False), gr.update(visible=True)

        nav_home_btn.click(fn=show_home, inputs=[], outputs=[page_home, page_analytics, page_profile])
        nav_analytics_btn.click(fn=show_analytics, inputs=[], outputs=[page_home, page_analytics, page_profile])
        nav_profile_btn.click(fn=show_profile, inputs=[], outputs=[page_home, page_analytics, page_profile])

    return demo

if __name__ == "__main__":
    demo = build_demo()

    # For Colab, `share=True` is often the easiest way to access the UI.
    share = os.getenv("GRADIO_SHARE", "true").lower() in {"1", "true", "yes"}
    server_name = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    server_port = int(os.getenv("GRADIO_SERVER_PORT", "7860"))

    demo.launch(share=share, server_name=server_name, server_port=server_port)
