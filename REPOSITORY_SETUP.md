# 🚀 Repository Setup Guide for Multilingual Code Runner

## Step 1: Install Git (if not already installed)

### Option A: Download from Official Website
1. Go to https://git-scm.com/download/win
2. Download the latest version for Windows
3. Run the installer with default settings
4. **Important**: Make sure to check "Add Git to PATH" during installation

### Option B: Using Package Manager
```powershell
# Using Chocolatey (if you have it)
choco install git

# Using Winget (Windows 10/11)
winget install Git.Git
```

## Step 2: Verify Git Installation
Open a new PowerShell window and run:
```powershell
git --version
```

## Step 3: Configure Git (First time only)
```powershell
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 4: Initialize Repository
In your project folder (`C:\Users\Nitu Hooda\OneDrive\Desktop\abc`), run:

```powershell
# Initialize Git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Multilingual Code Runner with 20+ languages"
```

## Step 5: Create GitHub Repository

### Method 1: Using GitHub Website
1. Go to https://github.com
2. Click "New repository" (green button)
3. Repository name: `multilingual-code-runner`
4. Description: `A beautiful Flask-based code runner supporting 20+ languages including 15 Indian languages`
5. Make it **Public** (recommended for open source)
6. **Don't** initialize with README (we already have one)
7. Click "Create repository"

### Method 2: Using GitHub CLI (if installed)
```powershell
gh repo create multilingual-code-runner --public --description "A beautiful Flask-based code runner supporting 20+ languages including 15 Indian languages"
```

## Step 6: Connect Local Repository to GitHub
```powershell
# Add remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/multilingual-code-runner.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 7: Verify Repository
1. Go to your GitHub repository
2. You should see all your files uploaded
3. The README.md should display beautifully with all the features

## 🎯 Repository Structure
Your repository will contain:
```
multilingual-code-runner/
├── app.py                 # Main Flask application
├── run.py                 # Easy startup script
├── requirements_simple.txt # Dependencies
├── README.md              # Project documentation
├── LICENSE                # MIT License
├── .gitignore             # Git ignore rules
├── templates/
│   └── index_simple.html  # Beautiful multilingual UI
└── translations/          # Translation files (if using Flask-Babel)
```

## 🌟 Repository Features
- ✅ **20+ Languages** including 15 Indian languages
- ✅ **Beautiful UI** with modern design
- ✅ **Code Execution** with Python support
- ✅ **Responsive Design** for all devices
- ✅ **Complete Documentation** with setup instructions
- ✅ **MIT License** for open source use

## 📝 Next Steps After Repository Creation

### 1. Add Topics/Tags to GitHub
Go to your repository → Settings → General → Topics, add:
- `python`
- `flask`
- `multilingual`
- `code-runner`
- `indian-languages`
- `web-application`
- `programming-tool`

### 2. Create a Release
1. Go to Releases → Create a new release
2. Tag version: `v1.0.0`
3. Release title: `Multilingual Code Runner v1.0.0`
4. Description: Copy from README.md features

### 3. Add Badges (Optional)
Add these to your README.md for a professional look:
```markdown
![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.2.5-green.svg)
![Languages](https://img.shields.io/badge/Languages-20+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
```

### 4. Enable GitHub Pages (Optional)
1. Go to Settings → Pages
2. Source: Deploy from a branch
3. Branch: main
4. This will create a live demo of your app

## 🔧 Troubleshooting

### Git Command Not Found
- Restart your terminal/PowerShell
- Check if Git is in PATH: `where git`
- Reinstall Git with "Add to PATH" option

### Permission Denied
- Use Personal Access Token instead of password
- Go to GitHub → Settings → Developer settings → Personal access tokens
- Generate new token with repo permissions

### Push Rejected
- Make sure you're pushing to the correct repository
- Check if remote URL is correct: `git remote -v`

## 🎉 Success!
Once completed, you'll have a professional GitHub repository that showcases your multilingual code runner with:
- Beautiful documentation
- Easy setup instructions
- Professional structure
- Open source license
- Multiple language support

Your repository will be ready to share with the world! 🌍
