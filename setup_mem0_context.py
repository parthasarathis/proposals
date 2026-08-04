import os
import json
from pathlib import Path
from mem0 import Memory

def scan_workspace(root_dir: str):
    workspace_data = []
    root = Path(root_dir)
    
    # Target important directories and file types
    ignore_dirs = {'.git', '__pycache__', '.venv', 'node_modules', 'ppt_extracted_images', 'ppt_slides_jpg', 'ppt_slides_png'}
    
    for path in root.rglob('*'):
        if any(ignored in path.parts for ignored in ignore_dirs):
            continue
            
        if path.is_file():
            # Include text/code/doc files
            if path.suffix in ['.tex', '.py', '.md', '.txt', '.json'] or path.name in ['UDYOGTECH_10PAGE_MASTER_PROPOSAL.tex']:
                try:
                    rel_path = path.relative_to(root)
                    content = path.read_text(encoding='utf-8', errors='ignore')
                    # Keep concise summaries/previews for mem0 indexing
                    summary = content[:1500] if len(content) > 1500 else content
                    workspace_data.append({
                        "file_path": str(rel_path),
                        "summary": summary
                    })
                except Exception as e:
                    print(f"Error reading {path}: {e}")

    return workspace_data

def init_mem0_store():
    # Configure mem0 local vector store / memory
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "location": ":memory:"
            }
        }
    }
    
    # Initialize Memory with default/custom config if available
    try:
        m = Memory()
        print("Mem0 initialized successfully!")
        return m
    except Exception as e:
        print(f"Mem0 default init notice: {e}")
        return None

if __name__ == "__main__":
    workspace_path = r"d:\proposals"
    print(f"Scanning workspace: {workspace_path}")
    files = scan_workspace(workspace_path)
    print(f"Found {len(files)} relevant files to index.")
    
    # Store workspace map in local JSON context for fast retrieval
    context_file = Path(workspace_path) / "WORKSPACE_CONTEXT.json"
    with open(context_file, "w", encoding="utf-8") as f:
        json.dump(files, f, indent=2)
        
    print(f"Saved workspace context to {context_file}")
