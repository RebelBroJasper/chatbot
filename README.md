# 💬 Enhanced AI Chatbot

An advanced Streamlit chatbot application powered by OpenAI's GPT models with extensive customization options and enhanced user experience.

## ✨ Features

### Core Functionality
- **Multiple GPT Models**: Choose from GPT-3.5-turbo, GPT-4, GPT-4-turbo, GPT-4o, and GPT-4o-mini
- **Streaming Responses**: Real-time response generation for better user experience
- **Persistent Chat History**: Messages persist across reruns within the same session

### Advanced Settings
- **Temperature Control**: Adjust response creativity (0.0 - 2.0)
- **Max Tokens Configuration**: Control response length (100 - 4000 tokens)
- **Custom System Prompts**: Define chatbot personality and behavior
- **Model Selection**: Switch between different OpenAI models on the fly

### User Experience
- **Sidebar Configuration**: All settings organized in an intuitive sidebar
- **Clear Chat**: Reset conversation with a single click
- **Export Chat History**: Download conversations as JSON with timestamps
- **Real-time Statistics**: Track message counts and conversation metrics
- **Comprehensive Error Handling**: Clear error messages for API issues

### UI/UX Enhancements
- **Wide Layout**: Optimized screen space usage
- **Visual Feedback**: Success indicators and status messages
- **Responsive Design**: Works seamlessly across different screen sizes
- **Professional Styling**: Clean and modern interface

## 🚀 How to Run

### Prerequisites
- Python 3.7 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/account/api-keys))

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run streamlit_app.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in your terminal

### Using the App

1. **Enter your OpenAI API Key** in the sidebar
2. **Configure settings** (optional):
   - Select your preferred model
   - Adjust temperature for response creativity
   - Set max tokens for response length
   - Customize the system prompt
3. **Start chatting** in the main interface
4. **Manage your conversation**:
   - Clear chat to start fresh
   - Export chat history for record-keeping
   - View statistics about your conversation

## 📋 Configuration Options

### Model Selection
- **gpt-3.5-turbo**: Fast and cost-effective (default)
- **gpt-4**: More capable, better reasoning
- **gpt-4-turbo**: Faster GPT-4 variant
- **gpt-4o**: Optimized GPT-4 model
- **gpt-4o-mini**: Compact GPT-4 variant

### Temperature Settings
- **0.0 - 0.3**: Focused and deterministic responses
- **0.4 - 0.7**: Balanced creativity and consistency (recommended)
- **0.8 - 2.0**: More creative and varied responses

### System Prompt Examples
- **Default**: "You are a helpful assistant."
- **Technical**: "You are an expert software engineer specializing in Python."
- **Creative**: "You are a creative writing assistant who helps with storytelling."
- **Educational**: "You are a patient tutor who explains concepts clearly."

## 🔒 Security Notes

- API keys are entered via password field (not visible on screen)
- Keys are stored only in session state (not persisted to disk)
- For production use, consider using Streamlit secrets management
- Never commit API keys to version control

## 📦 Dependencies

- **streamlit**: Web application framework
- **openai**: OpenAI API client library

## 🛠️ Troubleshooting

### Common Issues

**"Invalid API key" error**
- Verify your API key is correct
- Check that your OpenAI account is active
- Ensure you have available credits

**"Model not available" error**
- Some models require specific API access
- Try using gpt-3.5-turbo as a fallback
- Check your OpenAI account permissions

**"Quota exceeded" error**
- You've reached your API usage limit
- Check your OpenAI billing dashboard
- Consider upgrading your plan

## 📚 Learn More

- [Streamlit Documentation](https://docs.streamlit.io)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Build Conversational Apps Tutorial](https://docs.streamlit.io/develop/tutorials/llms/build-conversational-apps)

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📄 License

See LICENSE file for details.

## 🎯 Future Enhancements

Potential features for future versions:
- Multi-language support
- Conversation branching
- Message editing and regeneration
- Custom themes
- Voice input/output
- Image generation integration
- File upload and analysis
- Conversation search and filtering
