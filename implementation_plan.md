# Implementation Plan - Python & Streamlit Gemini Multimodal App

We will transition the application in `c:\Users\user\Desktop\HW3_cosmos_text2image` from a single-page HTML/JS app to a **Python + Streamlit Gemini Multimodal Playground**. We will also create all the required project and documentation files directly in the workspace.

## User Review Required

> [!IMPORTANT]
> - **Technology Stack**: Python 3.12 + Streamlit for the Web UI, calling Google's `google-generativeai` SDK or raw endpoints.
> - **API Configuration**: Direct integration with Google Gemini APIs. The app will feature a **Simulation Demo Mode** (with simulated smart responses and execution logs) and a **Live API Mode** (requires a valid `GEMINI_API_KEY`).
> - **Clean-Up**: We will remove the previous frontend files (`index.html`, `styles.css`) to keep the project clean.

## Proposed Changes

We will create/modify the following files in the workspace:

### Application Files

#### [NEW] [app.py](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/app.py)
- Streamlit application containing:
  - Sidebar for API Keys, Model selection (`gemini-1.5-flash`, `gemini-1.5-pro`), and hyperparameters (Temperature, Top P, Top K, Max Tokens).
  - Main tabbed navigation:
    1. **對話空間 (Multimodal Chat)**: Image upload (`st.file_uploader`) + Chat interface (`st.chat_message`, `st.chat_input`).
    2. **提示詞工程實驗室 (Prompt Lab)**: Form fields compiling Few-Shot, CoT, and Role-Play templates.
    3. **架構與監控 (Inference Monitor)**: Live execution log console, API pipeline diagram, and quick prompt recipes.

#### [NEW] [requirements.txt](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/requirements.txt)
- Python library dependencies: `streamlit`, `google-generativeai`, `pillow`.

### Documentation Files in Workspace

#### [MODIFY] [README.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/README.md)
- Complete project description following your requested headers:
  - **Project Overview**
  - **Features**
  - **Installation**
  - **Usage**
  - **Project Structure**
  - **Screenshots** (Table linking to generated screenshots)
  - **Future Work**

#### [NEW] [whitepaper.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/whitepaper.md)
- A detailed academic-style technical whitepaper on Prompt Engineering methodologies (Zero-Shot, Few-Shot, Chain-of-Thought) and Google Gemini model architecture (multimodal encoding, attention mechanisms).

#### [NEW] [walkthrough.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/walkthrough.md)
- Step-by-step verification guide demonstrating app run commands, screenshot previews, and test validation logs.

#### [NEW] [implementation_plan.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/implementation_plan.md)
- Copy of the technical plan saved in the workspace.

#### [NEW] [log.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/log.md)
- Developer timeline logging daily milestones, bug fixes, and feature integrations.

#### [DELETE] [index.html](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/index.html) / [app.js](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/app.js) / [styles.css](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/styles.css)
- Removing unused pure-frontend assets.

## Verification Plan

### Automated Tests
- Run `streamlit run app.py` to confirm the application launches on port 8501 without compile errors.

### Manual Verification
- Test image uploading and chat inference in both Simulation Mode and Live API Mode.
- Verify prompt compilation outputs in the Prompt Lab.
- Verify markdown rendering of the newly generated markdown documentation.
