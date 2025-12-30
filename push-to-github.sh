#!/bin/bash
# Push Restaurant Review Dashboard to GitHub
# Replace YOUR_USERNAME with your actual GitHub username

echo "🚀 Pushing Restaurant Review Dashboard to GitHub..."

# Add GitHub remote (replace YOUR_USERNAME with your actual username)
git remote add origin https://github.com/YOUR_USERNAME/restaurant-review-dashboard.git

# Rename branch to main (GitHub's default)
git branch -M main

# Push to GitHub
git push -u origin main

echo "✅ Successfully pushed to GitHub!"
echo "🌐 Your repository is now available at:"
echo "https://github.com/YOUR_USERNAME/restaurant-review-dashboard"