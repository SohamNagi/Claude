# Diplomatic Rephraser 🤝

A Streamlit web application that uses Large Language Models (LLMs) to transform controversial, harsh, or inflammatory statements into diplomatic, professional, and respectful language while preserving the core message.

## Features

### 🎯 Core Functionality
- **Multi-LLM Support**: Works with OpenAI GPT models and Anthropic Claude models
- **Tone Customization**: Choose from different diplomatic tones (diplomatic, formal, neutral, constructive, empathetic)
- **Real-time Rephrasing**: Instant transformation of controversial statements
- **History Tracking**: Keep track of all your rephrasings with timestamps and metrics

### 🔧 Technical Features
- **Single File Application**: Everything built in one Python file for easy deployment
- **API Key Management**: Secure input for API keys via sidebar
- **Export Functionality**: Download your rephrasing history as JSON
- **Responsive UI**: Clean, professional interface with custom styling
- **Error Handling**: Robust error handling for API failures

### 🎨 User Interface
- **Example Statements**: Pre-loaded controversial statements for testing
- **Multiple Input Methods**: Text area input or file upload
- **Side-by-side Comparison**: Original and rephrased text displayed together
- **Performance Metrics**: Response time and character count tracking

## Installation

1. **Clone or download** the files to your local machine

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys** (choose one or both):
   - **Option A**: Create a `.env` file from the template:
     ```bash
     cp .env.template .env
     # Edit .env and add your actual API keys
     ```
   - **Option B**: Enter API keys directly in the app sidebar when running

4. **Run the application**:
   ```bash
   streamlit run diplomatic_rephraser.py
   ```

## API Keys Setup

### OpenAI API Key
1. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Create a new API key
3. Add it to your `.env` file or enter in the app sidebar

### Anthropic API Key
1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Create an API key
3. Add it to your `.env` file or enter in the app sidebar

## Usage Examples

### Example Input:
> "This idea is completely stupid and whoever proposed it should be fired."

### Diplomatic Output:
> "This proposal may benefit from further refinement and consideration of alternative approaches. Perhaps we could explore different perspectives and collaborative solutions to address the underlying concerns."

### Example Input:
> "Management has no clue what they're doing and keeps making terrible decisions."

### Professional Output:
> "There appears to be a misalignment between management strategy and operational outcomes. It would be valuable to establish clearer communication channels and collaborative decision-making processes to improve organizational effectiveness."

## Available Tone Styles

1. **Diplomatic & Professional**: Formal, respectful, and solution-oriented
2. **Formal & Academic**: Scholarly tone with objective language
3. **Neutral & Objective**: Balanced perspective without emotional language
4. **Constructive & Solution-focused**: Emphasizes positive outcomes and collaboration
5. **Empathetic & Understanding**: Shows consideration for all perspectives

## Supported LLM Providers

### OpenAI Models
- **GPT-3.5 Turbo**: Fast and cost-effective for most use cases
- **GPT-4**: Higher quality output for complex rephrasings

### Anthropic Models
- **Claude 3 Sonnet**: Balanced performance and quality
- **Claude 3 Haiku**: Fast responses for simpler rephrasings

## File Structure

```
diplomatic_rephraser/
├── diplomatic_rephraser.py    # Main application (everything in one file!)
├── requirements.txt           # Python dependencies
├── .env.template             # API key template
├── README.md                 # This file
└── .env                      # Your API keys (create this)
```

## Features Breakdown

### Main Classes

1. **LLMProvider**: Base class for all LLM integrations
2. **OpenAIProvider**: OpenAI GPT integration with chat completions
3. **AnthropicProvider**: Anthropic Claude integration
4. **DiplomaticRephraser**: Main application logic and state management

### Key Functions

- **Text Rephrasing**: Core functionality with multiple provider support
- **History Management**: Track and export all rephrasings
- **API Key Configuration**: Secure key management
- **Tone Customization**: Multiple diplomatic styles
- **Performance Tracking**: Response time and character metrics

## Customization

### Adding New Tone Styles
Edit the `tone_options` dictionary in the sidebar section:

```python
tone_options = {
    "diplomatic": "Diplomatic & Professional",
    "formal": "Formal & Academic",
    "your_custom_tone": "Your Custom Description"
}
```

### Adding New LLM Providers
1. Create a new provider class inheriting from `LLMProvider`
2. Implement the `rephrase()` method
3. Add to the `setup_providers()` method in `DiplomaticRephraser`

### Modifying System Prompts
Each provider has customizable system messages and prompts. Edit the `_get_system_message()` and `_create_prompt()` methods.

## Security Notes

- API keys are handled securely and not stored permanently
- Environment variables are supported for production deployment
- No user data is stored on servers (runs locally)

## Troubleshooting

### Common Issues

1. **"No LLM providers available"**
   - Solution: Add valid API keys in the sidebar or `.env` file

2. **Import errors for openai/anthropic**
   - Solution: Install requirements with `pip install -r requirements.txt`

3. **API errors**
   - Check your API key validity and account credits
   - Verify network connectivity

4. **Streamlit not starting**
   - Ensure Streamlit is installed: `pip install streamlit`
   - Check Python version compatibility (3.7+)

## Future Enhancements

- [ ] Local LLM support (Ollama, GPT4All)
- [ ] Batch processing for multiple statements
- [ ] Sentiment analysis scoring
- [ ] Custom prompt templates
- [ ] Multi-language support
- [ ] Voice input/output
- [ ] Team collaboration features

## Contributing

This is a single-file application designed for simplicity. To contribute:

1. Fork the repository
2. Make changes to `diplomatic_rephraser.py`
3. Test thoroughly with different LLM providers
4. Submit a pull request with description of changes

## License

MIT License - feel free to use and modify as needed.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify API key configuration
3. Test with example statements
4. Check LLM provider status and credits

---

**Built with ❤️ using Streamlit and powered by AI**
