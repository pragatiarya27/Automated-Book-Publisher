# human_loop_editor.py

import os
from reviewer import run_reviewer
from voice_input import get_voice_input
from chromadb_store import save_version

# AI-generated content
ai_text = """
--- AI-WRITTEN TEXT START ---
The individual strolled into the house. He remarked he was joyful to see the child.
The lady glanced at the large room and smiled.
--- AI-WRITTEN TEXT END ---
"""

print("🧾 Loading AI-written content...\n")
print(ai_text)

# Optional reviewer step
input("🔁 Press Enter to run reviewer on this (or skip)...")
run_reviewer(ai_text)

# Get edit from human (via voice or type fallback)
print("\n✍️ Now it's your turn. Press Enter to start voice editing...")
input("🎤 Speak now (or skip to type)...")

edited_text = get_voice_input()

# If voice fails, fallback to manual
if not edited_text or edited_text.strip() == "":
    print("⚠️ Voice input failed or empty. Please type your version below:")
    edited_text = input("Your edited version: ")

# Show the edit
print("\n📝 Human Edited Version:\n", edited_text)

# --- VERSIONING SECTION ---
# Create version ID based on existing version count
version_number = 1
while os.path.exists("chroma_store"):
    existing_versions = os.listdir("chroma_store")
    version_number = len(existing_versions) + 1
    break

version_id = f"version_{version_number}"
save_version(edited_text, version_id)
