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
    }
}

def get_current_language():
    """Get current language from request"""
    lang = request.args.get('lang', 'en')
    return lang if lang in LANGUAGES else 'en'

def _(key):
    """Simple translation function"""
    lang = get_current_language()
    return TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)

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
    app.run(debug=True, host='0.0.0.0', port=5000)
