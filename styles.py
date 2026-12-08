CSS = """
:root {

    --career-bg: #07101f;

    --career-panel: #0d1728;
    --career-panel-soft: #111e33;

    --career-border: #223451;
    --career-border-soft: rgba(148, 163, 184, 0.14);

    --career-text: #f4f7fb;
    --career-muted: #9eacc0;

    --career-violet: #7c5cff;
    --career-blue: #3887ff;
    --career-cyan: #27c7d9;

}


/* ---------------------------------------------------------
   PAGE
--------------------------------------------------------- */

html,
body,
gradio-app {

    background:
        radial-gradient(
            circle at 8% 5%,
            rgba(124, 92, 255, 0.15),
            transparent 30%
        ),
        radial-gradient(
            circle at 92% 8%,
            rgba(39, 199, 217, 0.10),
            transparent 28%
        ),
        var(--career-bg) !important;

}


.gradio-container {

    width: 100% !important;

    max-width: 1180px !important;

    margin: 0 auto !important;

    padding:
        38px
        24px
        54px !important;

    background:
        transparent !important;

    color:
        var(--career-text) !important;

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif !important;

}


/* ---------------------------------------------------------
   HEADER
--------------------------------------------------------- */

#career-header {

    position: relative;

    overflow: hidden;

    padding:
        30px
        34px
        32px;

    margin-bottom:
        22px;

    border-radius:
        20px;

    border:
        1px solid
        rgba(255, 255, 255, 0.08);

    background:
        linear-gradient(
            120deg,
            rgba(92, 63, 211, 0.96) 0%,
            rgba(48, 113, 220, 0.93) 47%,
            rgba(22, 170, 190, 0.90) 100%
        );

    box-shadow:
        0 18px 50px
        rgba(0, 0, 0, 0.25);

}


#career-header::after {

    content: "";

    position: absolute;

    width: 340px;

    height: 340px;

    right: -120px;

    top: -170px;

    border-radius:
        50%;

    background:
        rgba(255, 255, 255, 0.08);

}


#career-header h1 {

    position:
        relative;

    z-index:
        2;

    margin:
        10px
        0
        8px;

    font-size:
        38px;

    line-height:
        1.1;

    font-weight:
        760;

    letter-spacing:
        -0.035em;

    color:
        white !important;

}


#career-header p {

    position:
        relative;

    z-index:
        2;

    max-width:
        760px;

    margin:
        0;

    color:
        rgba(255,255,255,0.90);

    font-size:
        15px;

    line-height:
        1.6;

}


.header-badge {

    position:
        relative;

    z-index:
        2;

    width:
        fit-content;

    display:
        flex;

    align-items:
        center;

    gap:
        7px;

    padding:
        6px
        10px;

    border-radius:
        999px;

    background:
        rgba(7, 16, 31, 0.20);

    border:
        1px solid
        rgba(255,255,255,0.14);

    color:
        rgba(255,255,255,0.93);

    font-size:
        12px;

    font-weight:
        600;

}


.status-dot {

    width:
        7px;

    height:
        7px;

    border-radius:
        50%;

    background:
        #5fffc4;

    box-shadow:
        0 0 10px
        rgba(95,255,196,0.8);

}


.skill-row {

    position:
        relative;

    z-index:
        2;

    display:
        flex;

    flex-wrap:
        wrap;

    gap:
        8px;

    margin-top:
        18px;

}


.skill-row span {

    padding:
        6px
        10px;

    border-radius:
        8px;

    background:
        rgba(7, 16, 31, 0.20);

    border:
        1px solid
        rgba(255,255,255,0.12);

    color:
        white;

    font-size:
        12px;

    font-weight:
        500;

}


/* ---------------------------------------------------------
   CARDS
--------------------------------------------------------- */

.section-card,
.chat-card {

    background:
        linear-gradient(
            180deg,
            rgba(16, 29, 49, 0.98),
            rgba(11, 22, 39, 0.98)
        ) !important;

    border:
        1px solid
        var(--career-border) !important;

    border-radius:
        18px !important;

    box-shadow:
        0 20px 50px
        rgba(0,0,0,0.20) !important;

}


.section-card {

    padding:
        18px
        20px
        20px !important;

    margin-bottom:
        18px !important;

}


.chat-card {

    padding:
        0
        0
        18px !important;

    overflow:
        hidden;

}


/* ---------------------------------------------------------
   SECTION TITLE
--------------------------------------------------------- */

.section-title {

    margin-bottom:
        14px;

}


.section-title h3,
.chat-heading h3 {

    margin:
        0;

    color:
        var(--career-text);

    font-size:
        17px;

    font-weight:
        650;

}


.section-title p,
.chat-heading p {

    margin:
        4px
        0
        0;

    color:
        var(--career-muted);

    font-size:
        13px;

    line-height:
        1.5;

}


/* ---------------------------------------------------------
   TOP PROMPT BUTTONS
--------------------------------------------------------- */

.prompt-row {

    gap:
        10px !important;

}


.prompt-button {

    min-height:
        46px !important;

    border:
        1px solid
        var(--career-border) !important;

    border-radius:
        11px !important;

    background:
        var(--career-panel-soft) !important;

    color:
        #dbe8f7 !important;

    font-size:
        13px !important;

    font-weight:
        550 !important;

    transition:
        all
        0.18s
        ease !important;

}


.prompt-button:hover {

    background:
        rgba(56, 135, 255, 0.12) !important;

    border-color:
        rgba(56, 135, 255, 0.60) !important;

    color:
        white !important;

    transform:
        translateY(-1px);

}


/* ---------------------------------------------------------
   CHAT HEADING
--------------------------------------------------------- */

.chat-heading {

    display:
        flex;

    align-items:
        center;

    gap:
        12px;

    padding:
        16px
        18px;

    border-bottom:
        1px solid
        var(--career-border-soft);

    background:
        rgba(13, 23, 40, 0.85);

}


.assistant-icon {

    display:
        flex;

    align-items:
        center;

    justify-content:
        center;

    width:
        38px;

    height:
        38px;

    border-radius:
        11px;

    background:
        linear-gradient(
            135deg,
            var(--career-blue),
            var(--career-violet)
        );

    color:
        white;

    font-size:
        12px;

    font-weight:
        750;

}


/* ---------------------------------------------------------
   CHAT WINDOW
--------------------------------------------------------- */

#career-chatbot {

    width:
        100% !important;

    max-width:
        none !important;

    min-height:
        430px !important;

    background:
        #091426 !important;

    border:
        0 !important;

    border-radius:
        0 !important;

}


#career-chatbot > div {

    width:
        100% !important;

    max-width:
        none !important;

}


.chatbot {

    width:
        100% !important;

    max-width:
        none !important;

    background:
        #091426 !important;

}


/* ---------------------------------------------------------
   CHAT MESSAGES
--------------------------------------------------------- */

.message-row {

    width:
        100% !important;

}


.message-row .message,
.message-row .bubble,
.message-row .message-bubble {

    max-width:
        76% !important;

    padding:
        11px
        14px !important;

    border-radius:
        14px !important;

    font-size:
        14px !important;

    line-height:
        1.6 !important;

}


.message-row.user-row .message,
.message-row.user-row .bubble,
.message-row.user-row .message-bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .bubble,
.message-row[data-role="user"] .message-bubble {

    background:
        linear-gradient(
            135deg,
            #3279ed,
            #7356e8
        ) !important;

    color:
        white !important;

    border:
        none !important;

}


.message-row.bot-row .message,
.message-row.bot-row .bubble,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .message-bubble {

    background:
        #12213a !important;

    color:
        #edf4ff !important;

    border:
        1px solid
        rgba(148,163,184,0.13) !important;

}


/* ---------------------------------------------------------
   STARTER QUESTIONS
--------------------------------------------------------- */

.starter-prompts {

    margin:
        14px
        16px
        0 !important;

    padding:
        14px !important;

    background:
        rgba(17, 30, 51, 0.75) !important;

    border:
        1px solid
        var(--career-border) !important;

    border-radius:
        14px !important;

}


.starter-title h3 {

    margin:
        0
        0
        10px
        0 !important;

    color:
        var(--career-text) !important;

    font-size:
        14px !important;

    font-weight:
        600 !important;

}


.starter-button {

    min-height:
        44px !important;

    background:
        #0f1b2f !important;

    border:
        1px solid
        var(--career-border) !important;

    border-radius:
        10px !important;

    color:
        #d8e3f0 !important;

    font-size:
        12px !important;

    text-align:
        left !important;

    padding:
        10px
        12px !important;

}


.starter-button:hover {

    background:
        rgba(56, 135, 255, 0.12) !important;

    border-color:
        rgba(56, 135, 255, 0.55) !important;

    color:
        white !important;

}


/* ---------------------------------------------------------
   INPUT
--------------------------------------------------------- */

.message-row-custom {

    align-items:
        stretch !important;

    gap:
        10px !important;

    margin:
        16px
        16px
        0 !important;

}


#message-input {

    flex:
        1 !important;

}


#message-input textarea {

    min-height:
        52px !important;

    background:
        #0a1629 !important;

    border:
        1px solid
        var(--career-border) !important;

    border-radius:
        12px !important;

    color:
        white !important;

    padding:
        13px
        15px !important;

    font-size:
        14px !important;

}


#message-input textarea:focus {

    border-color:
        var(--career-blue) !important;

    box-shadow:
        0 0 0 3px
        rgba(56,135,255,0.12) !important;

}


#send-button {

    width:
        105px !important;

    min-width:
        105px !important;

    min-height:
        52px !important;

    border:
        0 !important;

    border-radius:
        12px !important;

    background:
        linear-gradient(
            135deg,
            var(--career-blue),
            var(--career-violet)
        ) !important;

    color:
        white !important;

    font-size:
        13px !important;

    font-weight:
        650 !important;

}


/* ---------------------------------------------------------
   BOTTOM
--------------------------------------------------------- */

.bottom-actions {

    display:
        flex;

    align-items:
        center !important;

    justify-content:
        space-between !important;

    margin:
        10px
        16px
        0 !important;

}


.clear-button {

    width:
        auto !important;

    flex:
        0 0 auto !important;

    min-height:
        35px !important;

    border:
        1px solid
        var(--career-border) !important;

    border-radius:
        9px !important;

    background:
        transparent !important;

    color:
        var(--career-muted) !important;

    font-size:
        12px !important;

}


.clear-button:hover {

    color:
        white !important;

    border-color:
        var(--career-blue) !important;

}


.powered-text {

    color:
        var(--career-muted);

    font-size:
        11px;

    text-align:
        right;

}


/* ---------------------------------------------------------
   CLEAN GRADIO
--------------------------------------------------------- */

footer,
.built-with,
.show-api,
.api-docs {

    display:
        none !important;

}


.block {

    box-shadow:
        none !important;

}


/* ---------------------------------------------------------
   MOBILE
--------------------------------------------------------- */

@media
(max-width: 760px) {

    .gradio-container {

        padding:
            20px
            12px
            35px !important;

    }


    #career-header {

        padding:
            24px
            20px;

    }


    #career-header h1 {

        font-size:
            30px;

    }


    .prompt-row,
    .starter-prompts .row {

        flex-direction:
            column !important;

    }


    .prompt-button,
    .starter-button {

        width:
            100% !important;

    }


    .message-row .message,
    .message-row .bubble,
    .message-row .message-bubble {

        max-width:
            90% !important;

    }


    .powered-text {

        display:
            none;

    }

}
"""


JS = """
() => {

    document.title =
        "Thrisha | AI Career Twin";

    setTimeout(
        () => {

            const textarea =
                document.querySelector(
                    "textarea"
                );

            if (textarea) {
                textarea.focus();
            }

        },
        350
    );

}
"""