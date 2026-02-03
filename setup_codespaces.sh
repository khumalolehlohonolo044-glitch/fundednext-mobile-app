#!/bin/bash
# FundedNext APK Builder - GitHub Codespaces Setup Script

echo "🚀 Setting up FundedNext APK Builder in GitHub Codespaces..."
echo "=================================================="

# Update system
echo "📦 Updating system packages..."
sudo apt update -qq

# Install Java 11 (required for modern Android builds)
echo "☕ Installing Java 11..."
sudo apt install -y openjdk-11-jdk

# Set Java environment
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
echo 'export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64' >> ~/.bashrc
echo 'export PATH=$JAVA_HOME/bin:$PATH' >> ~/.bashrc

# Install Python dependencies
echo "🐍 Installing Python dependencies..."
pip install --user buildozer cython

# Install additional build tools
echo "🔧 Installing build tools..."
sudo apt install -y build-essential git unzip

# Install Android build dependencies
echo "📱 Installing Android build dependencies..."
sudo apt install -y libtool autotools-dev automake

# Create Android directories
echo "📁 Creating Android directories..."
mkdir -p ~/.android

# Verify Java installation
echo "✅ Verifying Java installation..."
java -version

# Verify buildozer installation
echo "✅ Verifying buildozer installation..."
~/.local/bin/buildozer --version

# Add local bin to PATH
echo 'export PATH=$HOME/.local/bin:$PATH' >> ~/.bashrc
export PATH=$HOME/.local/bin:$PATH

echo ""
echo "🎉 Setup completed successfully!"
echo "=================================================="
echo "✅ Java 11 installed"
echo "✅ Buildozer installed"
echo "✅ Build tools installed"
echo "✅ Android dependencies installed"
echo ""
echo "🚀 Ready to build your FundedNext APK!"
echo "Run: ./build_apk.sh"
echo ""