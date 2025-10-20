"""
Example usage of the AI Personal Assistant Agent.
This script demonstrates how to use the assistant programmatically.
"""

from datetime import datetime, timedelta
from storage import StorageManager
from models import Task, Note, TaskStatus, TaskPriority

def create_sample_data():
    """Create sample tasks and notes for demonstration."""
    print("📝 Creating sample data...")
    
    storage = StorageManager("example_data")
    
    # Create sample tasks
    tasks = [
        Task(
            title="Complete quarterly report",
            description="Finish the Q4 financial report and submit to management",
            priority=TaskPriority.HIGH,
            due_date=datetime.now() + timedelta(days=2),
            status=TaskStatus.IN_PROGRESS
        ),
        Task(
            title="Prepare presentation slides",
            description="Create slides for the client meeting next week",
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now() + timedelta(days=5),
            status=TaskStatus.NOT_STARTED
        ),
        Task(
            title="Review team performance",
            description="Analyze team metrics and provide feedback",
            priority=TaskPriority.LOW,
            due_date=datetime.now() + timedelta(days=7),
            status=TaskStatus.NOT_STARTED
        ),
        Task(
            title="Update project documentation",
            description="Document the recent changes to the system architecture",
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now() - timedelta(days=1),  # Overdue
            status=TaskStatus.NOT_STARTED
        )
    ]
    
    # Save tasks
    for task in tasks:
        storage.save_task(task)
        print(f"✅ Created task: {task.title}")
    
    # Create sample notes
    notes = [
        Note(
            content="Team meeting discussed the new project timeline. We need to accelerate the development phase by 2 weeks. The client is pushing for an earlier delivery date. Action items: 1) Review current sprint capacity 2) Identify potential bottlenecks 3) Schedule follow-up meeting with stakeholders"
        ),
        Note(
            content="Had a great conversation with the design team about the new UI mockups. They've incorporated all the feedback from last week's review. The color scheme looks much better now. Next steps: Get final approval from product manager and start implementation."
        ),
        Note(
            content="Budget review meeting: Q4 expenses are within limits but we need to be careful about Q1. The marketing campaign cost more than expected. Need to reallocate some funds from the development budget. Deadline for budget adjustments is next Friday."
        )
    ]
    
    # Save notes
    for note in notes:
        storage.save_note(note)
        print(f"✅ Created note: {note.content[:50]}...")
    
    print(f"📊 Created {len(tasks)} tasks and {len(notes)} notes")
    return storage

def demonstrate_features(storage):
    """Demonstrate various features of the assistant."""
    print("\n🔍 Demonstrating features...")
    
    # Show all tasks
    print("\n📋 All Tasks:")
    tasks = storage.load_tasks()
    for task in tasks:
        status_emoji = "✅" if task.status == TaskStatus.COMPLETED else "🔄" if task.status == TaskStatus.IN_PROGRESS else "⏳"
        priority_emoji = "🔴" if task.priority == TaskPriority.HIGH else "🟡" if task.priority == TaskPriority.MEDIUM else "🟢"
        print(f"  {status_emoji} {priority_emoji} {task.title} - Due: {task.due_date.strftime('%Y-%m-%d') if task.due_date else 'No due date'}")
    
    # Show overdue tasks
    print("\n🚨 Overdue Tasks:")
    overdue_tasks = storage.get_overdue_tasks()
    for task in overdue_tasks:
        print(f"  🔴 {task.title} - Was due: {task.due_date.strftime('%Y-%m-%d')}")
    
    # Show high priority tasks
    print("\n🔴 High Priority Tasks:")
    high_priority_tasks = storage.get_tasks_by_priority(TaskPriority.HIGH)
    for task in high_priority_tasks:
        print(f"  🔴 {task.title} - Status: {task.status.value}")
    
    # Show notes
    print("\n📝 All Notes:")
    notes = storage.load_notes()
    for i, note in enumerate(notes, 1):
        print(f"  {i}. {note.content[:100]}...")
    
    # Search notes
    print("\n🔍 Searching notes for 'meeting':")
    meeting_notes = storage.search_notes("meeting")
    for note in meeting_notes:
        print(f"  📝 {note.content[:80]}...")
    
    # Show statistics
    print("\n📊 Statistics:")
    stats = storage.get_statistics()
    task_stats = stats['tasks']
    note_stats = stats['notes']
    
    print(f"  Tasks: {task_stats['total']} total, {task_stats['completed']} completed, {task_stats['overdue']} overdue")
    print(f"  Notes: {note_stats['total']} total, {note_stats['with_summary']} with summaries")

def demonstrate_cli_usage():
    """Show example CLI commands."""
    print("\n💻 Example CLI Commands:")
    print("=" * 50)
    
    commands = [
        "# Add a new task",
        'python assistant.py add task "Finish project documentation" --priority high --due 2025-01-20',
        "",
        "# List all tasks",
        "python assistant.py list tasks",
        "",
        "# List only high priority tasks",
        "python assistant.py list tasks --priority high",
        "",
        "# Update a task status",
        "python assistant.py update task <task_id> --status completed",
        "",
        "# Add a note",
        'python assistant.py add note "Client meeting went well, they approved the new design mockups"',
        "",
        "# List notes",
        "python assistant.py list notes",
        "",
        "# Search notes",
        'python assistant.py list notes --search "client"',
        "",
        "# Get AI summary of notes",
        "python assistant.py summarize notes",
        "",
        "# Ask the AI assistant",
        'python assistant.py ask "What should I focus on today?"',
        "",
        "# Get focus recommendations",
        "python assistant.py focus",
        "",
        "# Show statistics",
        "python assistant.py stats"
    ]
    
    for command in commands:
        if command.startswith("#"):
            print(f"\033[36m{command}\033[0m")  # Cyan for comments
        elif command.startswith("python"):
            print(f"\033[32m{command}\033[0m")  # Green for commands
        else:
            print(command)

if __name__ == "__main__":
    print("🚀 AI Personal Assistant Agent - Examples")
    print("=" * 50)
    
    # Create sample data
    storage = create_sample_data()
    
    # Demonstrate features
    demonstrate_features(storage)
    
    # Show CLI usage
    demonstrate_cli_usage()
    
    print("\n🎉 Examples completed!")
    print("\nTo try the CLI interface, run:")
    print("python assistant.py --help")
    print("\nTo clean up example data, delete the 'example_data' folder.")
