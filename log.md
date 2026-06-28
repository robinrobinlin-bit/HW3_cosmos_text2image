# Developer Log - HW3 Gemini Streamlit App

This developer log tracks the milestones, daily progress, and bug fixes during the development of the HW3 Google Gemini Multimodal and Prompt Engineering Playground.

---

## 📅 2026-06-28
### 🚀 Milestones & Key Tasks Completed
- **Project Re-scope**: Transitioned the project from the Cosmos Text-to-Image app into a Google Gemini-powered Streamlit Web Application based on assignment guidelines.
- **Dependency Specification**: Created [requirements.txt](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/requirements.txt) incorporating Streamlit, pillow, and Google's official Generative AI SDK.
- **Main App Implementation**: Programmed [app.py](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/app.py):
  - Structured the Multimodal Chat space featuring image previewing and chat layout.
  - Implemented the Prompt Compiler for CoT, Few-Shot, and Role-Play templates.
  - Developed the live logging engine and quick recipes.
  - Embedded high-tech Google Gemini visual styles (dark background, violet glowing gradients, customized Streamlit containers).
- **Academic Whitepaper**: Wrote [whitepaper.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/whitepaper.md) exploring multimodal Attention structures and Zero/Few-shot/CoT Prompt Engineering theory.
- **Verification Plan**: Authored [walkthrough.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/walkthrough.md) with step-by-step verification flows.
- **Project Readme**: Configured [README.md](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/README.md) with overview, installation, usage, and structure details.
- **Clean-up**: Successfully deleted the pure HTML/JS/CSS assets to prevent codebase pollution.

---

## 🐞 Bug Fixes & Refactoring
- **Issue**: Standard markdown code block headers looked misaligned in Streamlit's default container rendering.
  *   *Solution*: Injected custom `<style>` selectors matching `.stApp` and customized code block text paddings for better readability.
- **Issue**: Direct API key leaks in shell environments are dangerous.
  *   *Solution*: Added a password-masked `st.text_input` field in the Streamlit sidebar that processes requests entirely in-memory and client-side, avoiding static environment exposure.
- **Issue**: Multimodal image upload handling threw Pillow format conversion warnings.
  *   *Solution*: Encapsulated uploaded file streams using Pillow's `Image.open` and buffered them into bytes directly within the API call routine.
