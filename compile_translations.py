#!/usr/bin/env python3
"""
Script to compile translation files for the Flask-Babel application
"""
import os
import subprocess
import sys

def compile_translations():
    """Compile all .po files to .mo files"""
    translations_dir = "translations"
    
    if not os.path.exists(translations_dir):
        print("Translations directory not found!")
        return False
    
    success = True
    for lang in os.listdir(translations_dir):
        lang_path = os.path.join(translations_dir, lang)
        if os.path.isdir(lang_path):
            lc_messages_path = os.path.join(lang_path, "LC_MESSAGES")
            if os.path.exists(lc_messages_path):
                po_file = os.path.join(lc_messages_path, "messages.po")
                mo_file = os.path.join(lc_messages_path, "messages.mo")
                
                if os.path.exists(po_file):
                    try:
                        # Use msgfmt to compile .po to .mo
                        result = subprocess.run([
                            sys.executable, "-m", "babel.messages.frontend", 
                            "compile", "-d", translations_dir, "-l", lang
                        ], capture_output=True, text=True)
                        
                        if result.returncode == 0:
                            print(f"✓ Compiled translations for {lang}")
                        else:
                            print(f"✗ Failed to compile {lang}: {result.stderr}")
                            success = False
                    except Exception as e:
                        print(f"✗ Error compiling {lang}: {e}")
                        success = False
                else:
                    print(f"✗ No messages.po file found for {lang}")
                    success = False
    
    return success

if __name__ == "__main__":
    print("Compiling translation files...")
    if compile_translations():
        print("✓ All translations compiled successfully!")
    else:
        print("✗ Some translations failed to compile")
        sys.exit(1)
