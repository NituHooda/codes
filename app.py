from flask import Flask, render_template, request, jsonify
import subprocess
import sys
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Simple language mapping
LANGUAGES = {
    'en': 'English',
    'hi': 'हिन्दी',
    'bn': 'বাংলা',  # Bengali
    'pa': 'ਪੰਜਾਬੀ',  # Punjabi
    'hr': 'हरियाणवी',  # Haryanvi
    'ta': 'தமிழ்',  # Tamil
    'te': 'తెలుగు',  # Telugu
    'gu': 'ગુજરાતી',  # Gujarati
    'mr': 'मराठी',  # Marathi
    'kn': 'ಕನ್ನಡ',  # Kannada
    'ml': 'മലയാളം',  # Malayalam
    'or': 'ଓଡ଼ିଆ',  # Odia
    'as': 'অসমীয়া',  # Assamese
    'ne': 'नेपाली',  # Nepali
    'ur': 'اردو',  # Urdu
    'es': 'Español',
    'fr': 'Français',
    'de': 'Deutsch',
    'zh': '中文',
    'ja': '日本語',
    'ar': 'العربية'
}

# Simple translations
TRANSLATIONS = {
    'en': {
        'title': 'Code Runner & Multilingual App',
        'code_editor': 'Code Editor',
        'enter_code': 'Enter your Python code here...',
        'run_code': 'Run Code',
        'executing': 'Executing code...',
        'output': 'Output',
        'output_placeholder': 'Output will appear here...',
        'footer': 'Multilingual Code Runner - Built with Flask'
    },
    'hi': {
        'title': 'कोड रनर और बहुभाषी ऐप',
        'code_editor': 'कोड संपादक',
        'enter_code': 'अपना Python कोड यहाँ दर्ज करें...',
        'run_code': 'कोड चलाएं',
        'executing': 'कोड निष्पादित हो रहा है...',
        'output': 'आउटपुट',
        'output_placeholder': 'आउटपुट यहाँ दिखाई देगा...',
        'footer': 'बहुभाषी कोड रनर - Flask के साथ निर्मित'
    },
    'es': {
        'title': 'Ejecutor de Código y Aplicación Multilingüe',
        'code_editor': 'Editor de Código',
        'enter_code': 'Ingrese su código Python aquí...',
        'run_code': 'Ejecutar Código',
        'executing': 'Ejecutando código...',
        'output': 'Salida',
        'output_placeholder': 'La salida aparecerá aquí...',
        'footer': 'Ejecutor de Código Multilingüe - Construido con Flask'
    },
    'fr': {
        'title': 'Exécuteur de Code et Application Multilingue',
        'code_editor': 'Éditeur de Code',
        'enter_code': 'Entrez votre code Python ici...',
        'run_code': 'Exécuter le Code',
        'executing': 'Exécution du code...',
        'output': 'Sortie',
        'output_placeholder': 'La sortie apparaîtra ici...',
        'footer': 'Exécuteur de Code Multilingue - Construit avec Flask'
    },
    'de': {
        'title': 'Code Runner & Mehrsprachige App',
        'code_editor': 'Code-Editor',
        'enter_code': 'Geben Sie hier Ihren Python-Code ein...',
        'run_code': 'Code Ausführen',
        'executing': 'Code wird ausgeführt...',
        'output': 'Ausgabe',
        'output_placeholder': 'Die Ausgabe wird hier erscheinen...',
        'footer': 'Mehrsprachiger Code Runner - Erstellt mit Flask'
    },
    'zh': {
        'title': '代码运行器和多语言应用',
        'code_editor': '代码编辑器',
        'enter_code': '在此输入您的Python代码...',
        'run_code': '运行代码',
        'executing': '正在执行代码...',
        'output': '输出',
        'output_placeholder': '输出将在此显示...',
        'footer': '多语言代码运行器 - 使用Flask构建'
    },
    'ja': {
        'title': 'コードランナー＆多言語アプリ',
        'code_editor': 'コードエディター',
        'enter_code': 'ここにPythonコードを入力してください...',
        'run_code': 'コードを実行',
        'executing': 'コードを実行中...',
        'output': '出力',
        'output_placeholder': '出力はここに表示されます...',
        'footer': '多言語コードランナー - Flaskで構築'
    },
    'ar': {
        'title': 'مشغل الكود والتطبيق متعدد اللغات',
        'code_editor': 'محرر الكود',
        'enter_code': 'أدخل كود Python الخاص بك هنا...',
        'run_code': 'تشغيل الكود',
        'executing': 'جاري تنفيذ الكود...',
        'output': 'المخرجات',
        'output_placeholder': 'ستظهر المخرجات هنا...',
        'footer': 'مشغل الكود متعدد اللغات - مبني بـ Flask'
    },
    'bn': {  # Bengali
        'title': 'কোড রানার এবং বহুভাষিক অ্যাপ',
        'code_editor': 'কোড এডিটর',
        'enter_code': 'আপনার Python কোড এখানে লিখুন...',
        'run_code': 'কোড চালান',
        'executing': 'কোড চালানো হচ্ছে...',
        'output': 'আউটপুট',
        'output_placeholder': 'আউটপুট এখানে দেখাবে...',
        'footer': 'বহুভাষিক কোড রানার - Flask দিয়ে তৈরি'
    },
    'pa': {  # Punjabi
        'title': 'ਕੋਡ ਰਨਰ ਅਤੇ ਬਹੁਭਾਸ਼ੀ ਐਪ',
        'code_editor': 'ਕੋਡ ਐਡੀਟਰ',
        'enter_code': 'ਆਪਣਾ Python ਕੋਡ ਇੱਥੇ ਲਿਖੋ...',
        'run_code': 'ਕੋਡ ਚਲਾਓ',
        'executing': 'ਕੋਡ ਚਲਾਇਆ ਜਾ ਰਿਹਾ ਹੈ...',
        'output': 'ਆਉਟਪੁੱਟ',
        'output_placeholder': 'ਆਉਟਪੁੱਟ ਇੱਥੇ ਦਿਖਾਈ ਦੇਵੇਗਾ...',
        'footer': 'ਬਹੁਭਾਸ਼ੀ ਕੋਡ ਰਨਰ - Flask ਨਾਲ ਬਣਾਇਆ'
    },
    'hr': {  # Haryanvi
        'title': 'कोड रनर और बहुभाषी ऐप',
        'code_editor': 'कोड एडिटर',
        'enter_code': 'अपना Python कोड यहाँ लिखो...',
        'run_code': 'कोड चलाओ',
        'executing': 'कोड चलाया जा रहा है...',
        'output': 'आउटपुट',
        'output_placeholder': 'आउटपुट यहाँ दिखाई देगा...',
        'footer': 'बहुभाषी कोड रनर - Flask से बनाया'
    },
    'ta': {  # Tamil
        'title': 'கோட் ரன்னர் மற்றும் பலமொழி ஆப்',
        'code_editor': 'கோட் எடிட்டர்',
        'enter_code': 'உங்கள் Python கோட் இங்கே எழுதுங்கள்...',
        'run_code': 'கோட் ரன்',
        'executing': 'கோட் இயக்கப்படுகிறது...',
        'output': 'வெளியீடு',
        'output_placeholder': 'வெளியீடு இங்கே தோன்றும்...',
        'footer': 'பலமொழி கோட் ரன்னர் - Flask உடன் உருவாக்கப்பட்டது'
    },
    'te': {  # Telugu
        'title': 'కోడ్ రన్నర్ మరియు బహుభాషా యాప్',
        'code_editor': 'కోడ్ ఎడిటర్',
        'enter_code': 'మీ Python కోడ్ ఇక్కడ వ్రాయండి...',
        'run_code': 'కోడ్ రన్',
        'executing': 'కోడ్ అమలు చేయబడుతోంది...',
        'output': 'అవుట్పుట్',
        'output_placeholder': 'అవుట్పుట్ ఇక్కడ కనిపిస్తుంది...',
        'footer': 'బహుభాషా కోడ్ రన్నర్ - Flaskతో నిర్మించబడింది'
    },
    'gu': {  # Gujarati
        'title': 'કોડ રનર અને બહુભાષી એપ',
        'code_editor': 'કોડ એડિટર',
        'enter_code': 'તમારો Python કોડ અહીં લખો...',
        'run_code': 'કોડ ચલાવો',
        'executing': 'કોડ ચલાવવામાં આવી રહ્યો છે...',
        'output': 'આઉટપુટ',
        'output_placeholder': 'આઉટપુટ અહીં દેખાશે...',
        'footer': 'બહુભાષી કોડ રનર - Flask સાથે બનાવેલ'
    },
    'mr': {  # Marathi
        'title': 'कोड रनर आणि बहुभाषी अॅप',
        'code_editor': 'कोड एडिटर',
        'enter_code': 'तुमचा Python कोड येथे लिहा...',
        'run_code': 'कोड चालवा',
        'executing': 'कोड चालवला जात आहे...',
        'output': 'आउटपुट',
        'output_placeholder': 'आउटपुट येथे दिसेल...',
        'footer': 'बहुभाषी कोड रनर - Flask सह बनवले'
    },
    'kn': {  # Kannada
        'title': 'ಕೋಡ್ ರನ್ನರ್ ಮತ್ತು ಬಹುಭಾಷಾ ಅಪ್ಲಿಕೇಶನ್',
        'code_editor': 'ಕೋಡ್ ಎಡಿಟರ್',
        'enter_code': 'ನಿಮ್ಮ Python ಕೋಡ್ ಇಲ್ಲಿ ಬರೆಯಿರಿ...',
        'run_code': 'ಕೋಡ್ ರನ್',
        'executing': 'ಕೋಡ್ ಚಲಾಯಿಸಲಾಗುತ್ತಿದೆ...',
        'output': 'ಔಟ್ಪುಟ್',
        'output_placeholder': 'ಔಟ್ಪುಟ್ ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ...',
        'footer': 'ಬಹುಭಾಷಾ ಕೋಡ್ ರನ್ನರ್ - Flask ನೊಂದಿಗೆ ನಿರ್ಮಿಸಲಾಗಿದೆ'
    },
    'ml': {  # Malayalam
        'title': 'കോഡ് റണ്ണർ ആൻഡ് മൾട്ടിലിംഗ്വൽ ആപ്പ്',
        'code_editor': 'കോഡ് എഡിറ്റർ',
        'enter_code': 'നിങ്ങളുടെ Python കോഡ് ഇവിടെ എഴുതുക...',
        'run_code': 'കോഡ് റൺ',
        'executing': 'കോഡ് പ്രവർത്തിപ്പിക്കുന്നു...',
        'output': 'ഔട്ട്പുട്ട്',
        'output_placeholder': 'ഔട്ട്പുട്ട് ഇവിടെ കാണിക്കും...',
        'footer': 'മൾട്ടിലിംഗ്വൽ കോഡ് റണ്ണർ - Flask ഉപയോഗിച്ച് നിർമ്മിച്ചത്'
    },
    'or': {  # Odia
        'title': 'କୋଡ୍ ରନର୍ ଏବଂ ବହୁଭାଷୀ ଆପ୍',
        'code_editor': 'କୋଡ୍ ଏଡିଟର୍',
        'enter_code': 'ଆପଣଙ୍କର Python କୋଡ୍ ଏଠାରେ ଲେଖନ୍ତୁ...',
        'run_code': 'କୋଡ୍ ଚଲାନ୍ତୁ',
        'executing': 'କୋଡ୍ ଚଲାଯାଉଛି...',
        'output': 'ଆଉଟପୁଟ୍',
        'output_placeholder': 'ଆଉଟପୁଟ୍ ଏଠାରେ ଦେଖାଯିବ...',
        'footer': 'ବହୁଭାଷୀ କୋଡ୍ ରନର୍ - Flask ସହିତ ନିର୍ମିତ'
    },
    'as': {  # Assamese
        'title': 'কোড ৰানাৰ আৰু বহুভাষিক এপ',
        'code_editor': 'কোড এডিটৰ',
        'enter_code': 'আপোনাৰ Python কোড ইয়াত লিখক...',
        'run_code': 'কোড চলাওক',
        'executing': 'কোড চলোৱা হৈছে...',
        'output': 'আউটপুট',
        'output_placeholder': 'আউটপুট ইয়াত দেখুৱাব...',
        'footer': 'বহুভাষিক কোড ৰানাৰ - Flask ৰে নিৰ্মিত'
    },
    'ne': {  # Nepali
        'title': 'कोड रनर र बहुभाषिक एप',
        'code_editor': 'कोड एडिटर',
        'enter_code': 'आफ्नो Python कोड यहाँ लेख्नुहोस्...',
        'run_code': 'कोड चलाउनुहोस्',
        'executing': 'कोड चलाइरहेको छ...',
        'output': 'आउटपुट',
        'output_placeholder': 'आउटपुट यहाँ देखिनेछ...',
        'footer': 'बहुभाषिक कोड रनर - Flask सँग निर्मित'
    },
    'ur': {  # Urdu
        'title': 'کوڈ رنر اور کثیراللسانی ایپ',
        'code_editor': 'کوڈ ایڈیٹر',
        'enter_code': 'اپنا Python کوڈ یہاں لکھیں...',
        'run_code': 'کوڈ چلائیں',
        'executing': 'کوڈ چلایا جا رہا ہے...',
        'output': 'آؤٹ پٹ',
        'output_placeholder': 'آؤٹ پٹ یہاں نظر آئے گا...',
        'footer': 'کثیراللسانی کوڈ رنر - Flask کے ساتھ بنایا گیا'
    }
}

def get_current_language():
    """Get current language from request"""
    lang = request.args.get('lang', 'en')
    return lang if lang in LANGUAGES else 'en'

@app.route('/')
def home():
    lang = get_current_language()
    return render_template('index_simple.html', 
                         lang=lang, 
                         languages=LANGUAGES,
                         t=TRANSLATIONS[lang])

@app.route('/execute_code', methods=['POST'])
def execute_code():
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        if language == 'python':
            # Execute Python code
            result = subprocess.run([sys.executable, '-c', code], 
                                  capture_output=True, text=True, timeout=10)
            return jsonify({
                'success': True,
                'output': result.stdout,
                'error': result.stderr
            })
        else:
            return jsonify({
                'success': False,
                'error': f'Language {language} not supported yet'
            })
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'error': 'Code execution timed out'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True)