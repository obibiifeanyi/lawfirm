#!/usr/bin/env python3
"""
Deployment script for Carlos Fernandez Law Firm
This script helps prepare the project for Vercel deployment
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed")
        print(f"Error: {e.stderr}")
        return False

def main():
    """Main deployment preparation function"""
    print("🚀 Carlos Fernandez Law Firm - Vercel Deployment Preparation")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ Error: manage.py not found. Please run this script from the project root.")
        sys.exit(1)
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        sys.exit(1)
    
    # Run migrations
    if not run_command("python manage.py migrate", "Running database migrations"):
        print("⚠️  Warning: Migrations failed, but continuing...")
    
    # Collect static files
    if not run_command("python manage.py collectstatic --noinput", "Collecting static files"):
        sys.exit(1)
    
    # Run tests (optional)
    print("\n🧪 Running tests...")
    test_result = subprocess.run("python manage.py test", shell=True, capture_output=True, text=True)
    if test_result.returncode == 0:
        print("✅ All tests passed")
    else:
        print("⚠️  Some tests failed, but continuing with deployment...")
    
    print("\n" + "=" * 60)
    print("🎉 Deployment preparation completed!")
    print("\nNext steps:")
    print("1. Commit your changes: git add . && git commit -m 'Prepare for deployment'")
    print("2. Push to GitHub: git push origin main")
    print("3. Deploy on Vercel: https://vercel.com")
    print("4. Set up custom domain: carlosfernandezlawfirm.online")
    print("\n📝 Don't forget to set environment variables in Vercel:")
    print("   - SECRET_KEY")
    print("   - DEBUG=False")
    print("   - DATABASE_URL (if using external database)")
    print("   - CLOUDINARY_URL (if using Cloudinary)")

if __name__ == "__main__":
    main()
