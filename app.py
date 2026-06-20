# app.py — Gradio Chat Interface (Task 4)
# To be implemented in the final submission

import gradio as gr

def answer_question(question: str) -> tuple[str, str]:
    # TODO: wire up RAG pipeline from src/rag_pipeline.py
    return "RAG pipeline not yet connected.", "No sources retrieved."

with gr.Blocks(title="CrediTrust Complaint Analyst") as demo:
    gr.Markdown("## CrediTrust — Intelligent Complaint Analysis")
    with gr.Row():
        question_box = gr.Textbox(label="Ask a question about customer complaints", lines=2)
    with gr.Row():
        submit_btn = gr.Button("Ask", variant="primary")
        clear_btn = gr.ClearButton([question_box])
    answer_box = gr.Textbox(label="Answer", lines=5, interactive=False)
    sources_box = gr.Textbox(label="Retrieved Sources", lines=8, interactive=False)

    submit_btn.click(fn=answer_question, inputs=question_box, outputs=[answer_box, sources_box])

if __name__ == "__main__":
    demo.launch()
