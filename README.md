# Multilingual Code Runner App

A modern Flask-based web application that provides code execution capabilities with multilingual support and beautiful UI.

## Features

- 🚀 **Code Execution**: Run Python code directly in the browser
- 🌍 **Multilingual Support**: Available in 20+ languages including 15 Indian languages with flag icons
- 🎨 **Modern UI**: Beautiful, responsive design with gradient backgrounds
- ⚡ **Real-time Output**: See code results instantly
- 🔒 **Safe Execution**: Code runs in a controlled environment with timeout protection

## Supported Languages

### Indian Languages
- 🇺🇸 English
- 🇮🇳 हिन्दी (Hindi)
- 🇮🇳 বাংলা (Bengali)
- 🇮🇳 ਪੰਜਾਬੀ (Punjabi)
- 🇮🇳 हरियाणवी (Haryanvi)
- 🇮🇳 தமிழ் (Tamil)
- 🇮🇳 తెలుగు (Telugu)
- 🇮🇳 ગુજરાતી (Gujarati)
- 🇮🇳 मराठी (Marathi)
- 🇮🇳 ಕನ್ನಡ (Kannada)
- 🇮🇳 മലയാളം (Malayalam)
- 🇮🇳 ଓଡ଼ିଆ (Odia)
- 🇮🇳 অসমীয়া (Assamese)
- 🇮🇳 नेपाली (Nepali)
- 🇮🇳 اردو (Urdu)

### International Languages
- 🇪🇸 Español (Spanish)
- 🇫🇷 Français (French)
- 🇩🇪 Deutsch (German)
- 🇨🇳 中文 (Chinese)
- 🇯🇵 日本語 (Japanese)
- 🇸🇦 العربية (Arabic)

## Quick Start

### Option 1: Using the run script (Recommended)
```bash
python run.py
```

### Option 2: Manual setup
```bash
# Install dependencies
pip install -r requirements.txt

# Compile translations
python compile_translations.py

# Run the application
python app.py
```

## Usage

1. **Start the application** using one of the methods above
2. **Open your browser** and go to `http://localhost:5000`
3. **Select a language** using the language buttons with flag icons
4. **Write Python code** in the code editor
5. **Click "Run Code"** to execute your code
6. **View the output** in the output panel

## Example Code

Try running this sample code:

```python
print("Hello, World!")
print("Welcome to the multilingual code runner!")

# Simple calculation
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print(f"Sum of numbers: {total}")

# Loop example
for i in range(3):
    print(f"Count: {i}")
```

## Project Structure

```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── run.py                # Easy startup script
├── compile_translations.py # Translation compiler
├── babel.cfg             # Babel configuration
├── templates/
│   └── index.html        # Main HTML template
└── translations/         # Translation files
    ├── en/LC_MESSAGES/
    ├── hi/LC_MESSAGES/
    ├── es/LC_MESSAGES/
    ├── fr/LC_MESSAGES/
    ├── de/LC_MESSAGES/
    ├── zh/LC_MESSAGES/
    ├── ja/LC_MESSAGES/
    └── ar/LC_MESSAGES/
```

## Security Notes

- Code execution is limited to 10 seconds timeout
- Only Python code execution is currently supported
- The application runs in debug mode for development

## Customization

### Adding New Languages

1. Add the language code to `app.config['LANGUAGES']` in `app.py`
2. Create a new directory in `translations/` with the language code
3. Add the language option to the template
4. Create translation files and compile them

### Styling

The application uses modern CSS with:
- Gradient backgrounds
- Glass-morphism effects
- Responsive design
- Font Awesome icons
- Smooth animations

## Troubleshooting

- **Translation not working**: Make sure to run `python compile_translations.py`
- **Code not executing**: Check that Python is properly installed
- **Styling issues**: Ensure Font Awesome CDN is accessible

## License

This project is open source and available under the MIT License.
