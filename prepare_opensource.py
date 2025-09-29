"""
Prepare the MCP portfolio for open-source deployment.
Removes all company-specific references and creates clean documentation.
"""

import re
from pathlib import Path
import shutil

def replace_in_file(file_path: Path, replacements: dict):
    """Replace multiple patterns in a file."""
    try:
        content = file_path.read_text(encoding='utf-8')
        original = content
        
        for old, new in replacements.items():
            # Case-sensitive replacement
            content = content.replace(old, new)
            # Case-insensitive for common variations
            content = re.sub(old, new, content, flags=re.IGNORECASE)
        
        if content != original:
            file_path.write_text(content, encoding='utf-8')
            print(f"✅ Updated: {file_path.relative_to(BASE_DIR)}")
            return True
        return False
    except Exception as e:
        print(f"❌ Error updating {file_path}: {e}")
        return False

# Base directory
BASE_DIR = Path(__file__).parent

# Replacement mappings
REPLACEMENTS = {
    "PhysicsX": "AI Platform",
    "physicsx": "ai-platform",
    "PhysicsX's": "the AI platform's",
    "PhysicsX AI Platform": "AI-powered simulation platform",
    "PhysicsX Platform": "AI simulation platform",
    "PhysicsX customer": "customer",
    "PhysicsX adoption": "platform adoption",
    "PhysicsX value proposition": "value proposition",
    "PhysicsX capabilities": "platform capabilities",
    "PhysicsX vs": "AI platform vs",
    "PhysicsX cost": "AI platform cost",
}

# Files to process (exclude venv, pycache, git)
def get_files_to_process():
    """Get all relevant files to process."""
    extensions = {'.py', '.md', '.txt', '.toml', '.json'}
    exclude_dirs = {'venv', '__pycache__', '.git', 'node_modules'}
    
    files = []
    for ext in extensions:
        for file in BASE_DIR.rglob(f"*{ext}"):
            # Skip if in excluded directory
            if any(excluded in file.parts for excluded in exclude_dirs):
                continue
            # Skip this script
            if file.name == 'prepare_opensource.py':
                continue
            files.append(file)
    
    return files

def main():
    """Main cleanup function."""
    print("🧹 Preparing MCP Portfolio for Open Source Deployment\n")
    print("=" * 60)
    
    files = get_files_to_process()
    print(f"\n📁 Found {len(files)} files to process\n")
    
    updated_count = 0
    for file_path in sorted(files):
        if replace_in_file(file_path, REPLACEMENTS):
            updated_count += 1
    
    print(f"\n{'=' * 60}")
    print(f"✅ Updated {updated_count} files")
    print(f"📦 Ready for deployment!")
    
    # Additional cleanup suggestions
    print(f"\n💡 Next Steps:")
    print("1. Review changes: git diff")
    print("2. Test all MCPs: python test_complete_solution.py")
    print("3. Initialize git: git init")
    print("4. Add remote: git remote add origin https://github.com/Jita81/AI-Driven-Manufacturing-Workflow.git")
    print("5. Push to GitHub: git add . && git commit -m 'Initial commit' && git push -u origin main")

if __name__ == "__main__":
    main()
