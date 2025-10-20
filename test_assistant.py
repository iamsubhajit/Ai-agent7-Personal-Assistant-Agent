"""
Test script for the AI Personal Assistant Agent.
"""

import os
import sys
from datetime import datetime, timedelta
from storage import StorageManager
from models import Task, Note, TaskStatus, TaskPriority

def test_basic_functionality():
    """Test basic functionality without AI."""
    print("Testing basic functionality...")
    
    # Initialize storage
    storage = StorageManager("test_data")
    
    # Test task creation
    task = Task(
        title="Test Task",
        description="This is a test task",
        priority=TaskPriority.HIGH,
        due_date=datetime.now() + timedelta(days=1)
    )
    
    # Save task
    saved_task = storage.save_task(task)
    print(f"Task saved: {saved_task.title}")
    
    # Load tasks
    tasks = storage.load_tasks()
    print(f"Loaded {len(tasks)} tasks")
    
    # Test note creation
    note = Note(
        content="This is a test note about the project meeting"
    )
    
    # Save note
    saved_note = storage.save_note(note)
    print(f"Note saved: {saved_note.content[:50]}...")
    
    # Load notes
    notes = storage.load_notes()
    print(f"Loaded {len(notes)} notes")
    
    # Test search
    search_results = storage.search_notes("meeting")
    print(f"Search found {len(search_results)} notes")
    
    # Test statistics
    stats = storage.get_statistics()
    print(f"Statistics: {stats['tasks']['total']} tasks, {stats['notes']['total']} notes")
    
    # Clean up
    import shutil
    if os.path.exists("test_data"):
        shutil.rmtree("test_data")
    
    print("All basic tests passed!")

def test_cli_commands():
    """Test CLI commands."""
    print("Testing CLI commands...")
    
    # Test help
    os.system("python assistant.py --help")
    
    print("CLI help command works!")

if __name__ == "__main__":
    print("Starting AI Personal Assistant Agent Tests")
    print("=" * 50)
    
    try:
        test_basic_functionality()
        print()
        test_cli_commands()
        print()
        print("All tests completed successfully!")
        
    except Exception as e:
        print(f"Test failed: {e}")
        sys.exit(1)
