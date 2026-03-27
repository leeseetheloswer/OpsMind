import gradio as gr
from services.k8s_client import get_abnormal_pods

def chat_fn(message, history):
    if "异常" in message:
        pods = get_abnormal_pods()
        return f"异常Pod：{pods}"
    return "暂不支持"

gr.ChatInterface(fn=chat_fn).launch()