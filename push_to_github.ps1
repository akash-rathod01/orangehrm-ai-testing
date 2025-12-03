# Quick GitHub Push Script
# Run this after creating your GitHub repository

Write-Host "🚀 GitHub Push Helper Script" -ForegroundColor Green
Write-Host "================================`n" -ForegroundColor Green

# Get GitHub username
$username = Read-Host "Enter your GitHub username"

# Get repository name
$repoName = Read-Host "Enter repository name (default: orangehrm-ai-testing)"
if ([string]::IsNullOrWhiteSpace($repoName)) {
    $repoName = "orangehrm-ai-testing"
}

Write-Host "`n📦 Initializing Git repository..." -ForegroundColor Yellow

# Initialize git if not already
if (!(Test-Path ".git")) {
    git init
    Write-Host "✅ Git initialized" -ForegroundColor Green
}
else {
    Write-Host "✅ Git already initialized" -ForegroundColor Green
}

# Add all files
Write-Host "`n📝 Adding files..." -ForegroundColor Yellow
git add .
Write-Host "✅ Files added" -ForegroundColor Green

# Create commit
Write-Host "`n💾 Creating commit..." -ForegroundColor Yellow
git commit -m "Initial commit: AI-Powered OrangeHRM Testing Framework with Self-Healing"
Write-Host "✅ Commit created" -ForegroundColor Green

# Add remote
Write-Host "`n🔗 Adding remote repository..." -ForegroundColor Yellow
$remoteUrl = "https://github.com/$username/$repoName.git"
git remote add origin $remoteUrl 2>$null
if ($LASTEXITCODE -ne 0) {
    git remote set-url origin $remoteUrl
}
Write-Host "✅ Remote added: $remoteUrl" -ForegroundColor Green

# Set branch to main
Write-Host "`n🌿 Setting branch to main..." -ForegroundColor Yellow
git branch -M main
Write-Host "✅ Branch set to main" -ForegroundColor Green

# Push to GitHub
Write-Host "`n🚀 Pushing to GitHub..." -ForegroundColor Yellow
Write-Host "⚠️  You may be prompted for credentials" -ForegroundColor Cyan
Write-Host "   Use your GitHub Personal Access Token as password`n" -ForegroundColor Cyan

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ SUCCESS! Project pushed to GitHub!" -ForegroundColor Green
    Write-Host "`n🌐 View your repository at:" -ForegroundColor Cyan
    Write-Host "   https://github.com/$username/$repoName`n" -ForegroundColor White
}
else {
    Write-Host "`n❌ Push failed. Please check your credentials and try again." -ForegroundColor Red
    Write-Host "   Make sure you've created the repository on GitHub first.`n" -ForegroundColor Yellow
}

Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
