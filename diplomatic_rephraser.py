#!/usr/bin/env python3
"""
Diplomatic Rephraser - A Streamlit App
Rephrases controversial statements into diplomatic, professional language using LLMs.
"""

import streamlit as st
import os
import json
import time
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import LLM libraries
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

try:
    import anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False


class LLMProvider:
    """Base class for LLM providers"""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def rephrase(self, text: str, tone: str = "diplomatic") -> str:
        raise NotImplementedError


class OpenAIProvider(LLMProvider):
    """OpenAI GPT provider"""

    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        super().__init__(api_key)
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model

    def rephrase(self, text: str, tone: str = "diplomatic") -> str:
        prompt = self._create_prompt(text, tone)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self._get_system_message()},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error: {str(e)}"

    def _create_prompt(self, text: str, tone: str) -> str:
        return f"""
        Please rephrase the following statement to be more {tone} and professional while maintaining the core message:

        Original statement: "{text}"

        Rephrased statement:
        """

    def _get_system_message(self) -> str:
        return """You are a diplomatic communication expert. Your role is to rephrase controversial, harsh, or inflammatory statements into diplomatic, professional, and respectful language while preserving the core message and intent. Focus on:

        1. Using neutral, respectful language
        2. Avoiding inflammatory words or phrases
        3. Presenting ideas constructively
        4. Maintaining professionalism
        5. Being inclusive and considerate
        6. Using diplomatic vocabulary and phrasing

        Always provide only the rephrased statement without additional commentary."""


class AnthropicProvider(LLMProvider):
    """Anthropic Claude provider"""

    def __init__(self, api_key: str, model: str = "claude-3-sonnet-20240229"):
        super().__init__(api_key)
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def rephrase(self, text: str, tone: str = "diplomatic") -> str:
        prompt = self._create_prompt(text, tone)

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=500,
                temperature=0.7,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return response.content[0].text.strip()
        except Exception as e:
            return f"Error: {str(e)}"

    def _create_prompt(self, text: str, tone: str) -> str:
        return f"""You are a diplomatic communication expert. Your role is to rephrase controversial, harsh, or inflammatory statements into diplomatic, professional, and respectful language while preserving the core message and intent.

        Please rephrase the following statement to be more {tone} and professional:

        Original statement: "{text}"

        Focus on:
        - Using neutral, respectful language
        - Avoiding inflammatory words or phrases
        - Presenting ideas constructively
        - Maintaining professionalism
        - Being inclusive and considerate

        Provide only the rephrased statement:"""


class LocalLLMProvider(LLMProvider):
    """Local/Open-source LLM provider (placeholder for future implementation)"""

    def __init__(self, api_key: str = None):
        super().__init__(api_key)

    def rephrase(self, text: str, tone: str = "diplomatic") -> str:
        return "Local LLM not implemented yet. Please use OpenAI or Anthropic."


class DiplomaticRephraser:
    """Main application class"""

    def __init__(self):
        self.providers = {}
        self.history = []
        self.setup_providers()

    def setup_providers(self):
        """Setup available LLM providers"""
        # OpenAI
        if OPENAI_AVAILABLE:
            openai_key = os.getenv("OPENAI_API_KEY") or st.session_state.get(
                "openai_api_key", "")
            if openai_key:
                self.providers["OpenAI GPT-3.5"] = OpenAIProvider(
                    openai_key, "gpt-3.5-turbo")
                self.providers["OpenAI GPT-4"] = OpenAIProvider(
                    openai_key, "gpt-4")

        # Anthropic
        if ANTHROPIC_AVAILABLE:
            anthropic_key = os.getenv("ANTHROPIC_API_KEY") or st.session_state.get(
                "anthropic_api_key", "")
            if anthropic_key:
                self.providers["Claude 3 Sonnet"] = AnthropicProvider(
                    anthropic_key, "claude-3-sonnet-20240229")
                self.providers["Claude 3 Haiku"] = AnthropicProvider(
                    anthropic_key, "claude-3-haiku-20240307")

    def rephrase_text(self, text: str, provider_name: str, tone: str = "diplomatic") -> Tuple[str, float]:
        """Rephrase text using specified provider"""
        if provider_name not in self.providers:
            return "Provider not available", 0.0

        start_time = time.time()
        result = self.providers[provider_name].rephrase(text, tone)
        end_time = time.time()

        # Add to history
        self.history.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "original": text,
            "rephrased": result,
            "provider": provider_name,
            "tone": tone,
            "response_time": end_time - start_time
        })

        return result, end_time - start_time

    def get_available_providers(self) -> List[str]:
        """Get list of available providers"""
        return list(self.providers.keys())

    def export_history(self) -> str:
        """Export history as JSON"""
        return json.dumps(self.history, indent=2)


def main():
    """Main Streamlit application"""
    st.set_page_config(
        page_title="Diplomatic Rephraser",
        page_icon="🤝",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        background-color: #f8f9fa;
        margin: 1rem 0;
    }
    .original-text {
        background-color: #fff2cc;
        border-left: 4px solid #ffa500;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .rephrased-text {
        background-color: #e8f5e8;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

    # Initialize session state
    if 'rephraser' not in st.session_state:
        st.session_state.rephraser = DiplomaticRephraser()

    # Header
    st.markdown('<h1 class="main-header">🤝 Diplomatic Rephraser</h1>',
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Transform controversial statements into diplomatic, professional language using AI</p>', unsafe_allow_html=True)

    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        # API Keys section
        st.subheader("API Keys")

        if OPENAI_AVAILABLE:
            openai_key = st.text_input(
                "OpenAI API Key",
                type="password",
                value=st.session_state.get("openai_api_key", ""),
                help="Enter your OpenAI API key to use GPT models"
            )
            if openai_key:
                st.session_state.openai_api_key = openai_key

        if ANTHROPIC_AVAILABLE:
            anthropic_key = st.text_input(
                "Anthropic API Key",
                type="password",
                value=st.session_state.get("anthropic_api_key", ""),
                help="Enter your Anthropic API key to use Claude models"
            )
            if anthropic_key:
                st.session_state.anthropic_api_key = anthropic_key

        # Refresh providers when keys are updated
        if st.button("🔄 Refresh Providers"):
            st.session_state.rephraser.setup_providers()
            st.rerun()

        # Tone selection
        st.subheader("Tone Settings")
        tone_options = {
            "diplomatic": "Diplomatic & Professional",
            "formal": "Formal & Academic",
            "neutral": "Neutral & Objective",
            "constructive": "Constructive & Solution-focused",
            "empathetic": "Empathetic & Understanding"
        }

        selected_tone = st.selectbox(
            "Select Tone Style",
            options=list(tone_options.keys()),
            format_func=lambda x: tone_options[x],
            index=0
        )

        # Provider selection
        st.subheader("AI Provider")
        available_providers = st.session_state.rephraser.get_available_providers()

        if not available_providers:
            st.warning(
                "⚠️ No LLM providers available. Please add API keys above.")
            selected_provider = None
        else:
            selected_provider = st.selectbox(
                "Choose AI Model",
                options=available_providers,
                index=0
            )

    # Main interface
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📝 Original Statement")

        # Text input options
        input_method = st.radio(
            "Input Method",
            ["Text Area", "File Upload"],
            horizontal=True
        )

        if input_method == "Text Area":
            original_text = st.text_area(
                "Enter your controversial statement here:",
                height=200,
                placeholder="Type or paste the statement you'd like to rephrase..."
            )
        else:
            uploaded_file = st.file_uploader(
                "Upload a text file",
                type=['txt'],
                help="Upload a .txt file containing the statement to rephrase"
            )
            if uploaded_file is not None:
                original_text = str(uploaded_file.read(), "utf-8")
            else:
                original_text = ""

        # Example statements
        st.subheader("💡 Example Statements")
        examples = [
            "This idea is completely stupid and whoever proposed it should be fired.",
            "The competition is stealing our customers with their inferior products.",
            "Management has no clue what they're doing and keeps making terrible decisions.",
            "This policy is unfair and discriminates against certain groups.",
            "The other team failed miserably and cost us the project."
        ]

        selected_example = st.selectbox(
            "Choose an example (optional):",
            [""] + examples,
            index=0
        )

        if selected_example and st.button("📋 Use Example"):
            original_text = selected_example
            st.rerun()

    with col2:
        st.subheader("🤝 Diplomatic Version")

        if st.button("✨ Rephrase Statement", type="primary", disabled=not (original_text and selected_provider)):
            if not original_text.strip():
                st.error("Please enter a statement to rephrase.")
            elif not selected_provider:
                st.error("Please configure an API key and select a provider.")
            else:
                with st.spinner(f"Rephrasing with {selected_provider}..."):
                    rephrased_text, response_time = st.session_state.rephraser.rephrase_text(
                        original_text.strip(),
                        selected_provider,
                        selected_tone
                    )

                # Display results
                if rephrased_text.startswith("Error:"):
                    st.error(rephrased_text)
                else:
                    st.markdown('<div class="original-text">',
                                unsafe_allow_html=True)
                    st.markdown("**Original:**")
                    st.write(original_text)
                    st.markdown('</div>', unsafe_allow_html=True)

                    st.markdown('<div class="rephrased-text">',
                                unsafe_allow_html=True)
                    st.markdown("**Diplomatic Version:**")
                    st.write(rephrased_text)
                    st.markdown('</div>', unsafe_allow_html=True)

                    # Metrics
                    col_metrics1, col_metrics2, col_metrics3 = st.columns(3)
                    with col_metrics1:
                        st.metric("Response Time", f"{response_time:.2f}s")
                    with col_metrics2:
                        st.metric("Original Length",
                                  f"{len(original_text)} chars")
                    with col_metrics3:
                        st.metric("New Length", f"{len(rephrased_text)} chars")

                    # Copy button
                    st.text_area("Copy rephrased text:",
                                 rephrased_text, height=100)

    # History section
    if st.session_state.rephraser.history:
        st.header("📊 History")

        col_hist1, col_hist2 = st.columns([3, 1])

        with col_hist1:
            st.subheader("Recent Rephrasings")

        with col_hist2:
            if st.button("📥 Export History"):
                history_json = st.session_state.rephraser.export_history()
                st.download_button(
                    label="Download JSON",
                    data=history_json,
                    file_name=f"rephraser_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json"
                )

        # Display recent history
        for i, entry in enumerate(reversed(st.session_state.rephraser.history[-5:])):
            with st.expander(f"{entry['timestamp']} - {entry['provider']}", expanded=False):
                col_h1, col_h2 = st.columns(2)

                with col_h1:
                    st.markdown("**Original:**")
                    st.write(entry['original'])

                with col_h2:
                    st.markdown("**Rephrased:**")
                    st.write(entry['rephrased'])

                st.caption(
                    f"Provider: {entry['provider']} | Tone: {entry['tone']} | Response Time: {entry['response_time']:.2f}s")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
        <p>🤝 Diplomatic Rephraser - Transforming communication for better understanding</p>
        <p><small>Built with Streamlit • Powered by AI</small></p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
