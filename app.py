from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS
from dotenv import load_dotenv
import gradio as gr
import os


# ---------------------------------------------------------
# ENVIRONMENT
# ---------------------------------------------------------

load_dotenv()

MODEL_NAME = "openrouter/free"

openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

openai = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=openrouter_api_key
)

system = [
    {
        "role": "system",
        "content": TWIN_SYSTEM_PROMPT
    }
]


# ---------------------------------------------------------
# AI CHAT LOGIC
# ---------------------------------------------------------

def chat(message, history):
    history = history or []

    messages = (
        system
        + history
        + [
            {
                "role": "user",
                "content": message
            }
        ]
    )

    response = openai.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=tools
    )

    while response.choices[0].finish_reason == "tool_calls":
        assistant_message = response.choices[0].message
        tool_calls = assistant_message.tool_calls

        results = handle_tool_calls(tool_calls)

        messages.append(assistant_message)
        messages.extend(results)

        response = openai.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=tools
        )

    return response.choices[0].message.content


# ---------------------------------------------------------
# RESPOND
# ---------------------------------------------------------

def respond(message, history):
    if not message or not message.strip():
        return history or [], ""

    history = history or []

    try:
        reply = chat(message, history)

        updated_history = history + [
            {
                "role": "user",
                "content": message
            },
            {
                "role": "assistant",
                "content": reply
            }
        ]

        return updated_history, ""

    except Exception as e:
        print(f"Chat error: {e}")

        updated_history = history + [
            {
                "role": "user",
                "content": message
            },
            {
                "role": "assistant",
                "content": (
                    "I couldn't generate a response right now. "
                    "Please try again."
                )
            }
        ]

        return updated_history, ""


# ---------------------------------------------------------
# QUICK PROMPTS
# ---------------------------------------------------------

def prompt_ai_projects():
    return "What AI projects has Thrisha built?"


def prompt_skills():
    return "What are Thrisha's strongest technical skills?"


def prompt_career():
    return (
        "Tell me about Thrisha's career journey "
        "and transition into AI Engineering."
    )


def prompt_trading():
    return (
        "Tell me about Thrisha's Trading Simulation Agent project."
    )


def clear_chat():
    return [], ""


# ---------------------------------------------------------
# UI
# ---------------------------------------------------------

with gr.Blocks(
    title="Thrisha's AI Career Twin"
) as demo:

    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    gr.HTML(
        """
        <div id="career-header">

            <div class="header-badge">
                <span class="status-dot"></span>
                AI Career Twin Online
            </div>

            <h1>
                Thrisha's AI Career Twin
            </h1>

            <p>
                Explore my AI journey, projects,
                technical skills, professional experience,
                and career goals through an interactive
                AI-powered professional twin.
            </p>

            <div class="skill-row">
                <span>AI Engineering</span>
                <span>Agentic AI</span>
                <span>Generative AI</span>
                <span>RAG</span>
                <span>CrewAI</span>
                <span>LangGraph</span>
                <span>MCP</span>
            </div>

        </div>
        """
    )


    # -----------------------------------------------------
    # TOP QUICK TOPICS
    # -----------------------------------------------------

    with gr.Group(
        elem_classes=["section-card"]
    ):

        gr.HTML(
            """
            <div class="section-title">

                <h3>
                    Start a conversation
                </h3>

                <p>
                    Choose a topic below or ask your
                    own question about Thrisha's
                    professional background.
                </p>

            </div>
            """
        )

        with gr.Row(
            elem_classes=["prompt-row"]
        ):

            project_button = gr.Button(
                "AI Projects",
                elem_classes=["prompt-button"]
            )

            skills_button = gr.Button(
                "Technical Skills",
                elem_classes=["prompt-button"]
            )

            career_button = gr.Button(
                "Career Journey",
                elem_classes=["prompt-button"]
            )

            trading_button = gr.Button(
                "Trading Simulation Agent",
                elem_classes=["prompt-button"]
            )


    # -----------------------------------------------------
    # CHAT CARD
    # -----------------------------------------------------

    with gr.Group(
        elem_classes=["chat-card"]
    ):

        gr.HTML(
            """
            <div class="chat-heading">

                <div>
                    <span class="assistant-icon">
                        AI
                    </span>
                </div>

                <div>

                    <h3>
                        Career Assistant
                    </h3>

                    <p>
                        Ask about projects, AI skills,
                        experience, technologies,
                        or career goals.
                    </p>

                </div>

            </div>
            """
        )


        # -------------------------------------------------
        # CHATBOT
        # -------------------------------------------------

        chatbot = gr.Chatbot(
            value=[],
            show_label=False,
            height=430,
            elem_id="career-chatbot"
        )


        # -------------------------------------------------
        # STARTER QUESTIONS
        # -------------------------------------------------

        with gr.Group(
            elem_classes=["starter-prompts"]
        ):

            gr.Markdown(
                "### Try a quick question",
                elem_classes=["starter-title"]
            )

            with gr.Row():

                starter_1 = gr.Button(
                    "Tell me about Thrisha's background and experience.",
                    elem_classes=["starter-button"]
                )

                starter_2 = gr.Button(
                    "What AI projects is Thrisha working on?",
                    elem_classes=["starter-button"]
                )

            with gr.Row():

                starter_3 = gr.Button(
                    "What are Thrisha's strongest technical skills?",
                    elem_classes=["starter-button"]
                )

                starter_4 = gr.Button(
                    "How can I get in touch with Thrisha?",
                    elem_classes=["starter-button"]
                )


        # -------------------------------------------------
        # INPUT
        # -------------------------------------------------

        with gr.Row(
            elem_classes=["message-row-custom"]
        ):

            message_box = gr.Textbox(
                placeholder=(
                    "Ask something about "
                    "Thrisha's career..."
                ),
                show_label=False,
                lines=1,
                max_lines=4,
                container=False,
                elem_id="message-input"
            )

            send_button = gr.Button(
                "Send",
                variant="primary",
                elem_id="send-button"
            )


        # -------------------------------------------------
        # BOTTOM
        # -------------------------------------------------

        with gr.Row(
            elem_classes=["bottom-actions"]
        ):

            clear_button = gr.Button(
                "Clear conversation",
                elem_classes=["clear-button"]
            )

            gr.HTML(
                """
                <div class="powered-text">
                    Powered by OpenRouter +
                    professional career context
                </div>
                """
            )


    # -----------------------------------------------------
    # TOP QUICK PROMPT EVENTS
    # -----------------------------------------------------

    project_button.click(
        fn=prompt_ai_projects,
        outputs=message_box
    )

    skills_button.click(
        fn=prompt_skills,
        outputs=message_box
    )

    career_button.click(
        fn=prompt_career,
        outputs=message_box
    )

    trading_button.click(
        fn=prompt_trading,
        outputs=message_box
    )


    # -----------------------------------------------------
    # STARTER QUESTION EVENTS
    # -----------------------------------------------------

    starter_1.click(
        fn=lambda: "Tell me about Thrisha's background and experience.",
        outputs=message_box
    )

    starter_2.click(
        fn=lambda: "What AI projects is Thrisha working on?",
        outputs=message_box
    )

    starter_3.click(
        fn=lambda: "What are Thrisha's strongest technical skills?",
        outputs=message_box
    )

    starter_4.click(
        fn=lambda: "How can I get in touch with Thrisha?",
        outputs=message_box
    )


    # -----------------------------------------------------
    # SEND
    # -----------------------------------------------------

    message_box.submit(
        fn=respond,
        inputs=[
            message_box,
            chatbot
        ],
        outputs=[
            chatbot,
            message_box
        ]
    )

    send_button.click(
        fn=respond,
        inputs=[
            message_box,
            chatbot
        ],
        outputs=[
            chatbot,
            message_box
        ]
    )


    # -----------------------------------------------------
    # CLEAR
    # -----------------------------------------------------

    clear_button.click(
        fn=clear_chat,
        outputs=[
            chatbot,
            message_box
        ]
    )


# ---------------------------------------------------------
# RUN
# ---------------------------------------------------------

if __name__ == "__main__":
    demo.launch(
        css=CSS,
        js=JS,
        theme=gr.themes.Base(),
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )