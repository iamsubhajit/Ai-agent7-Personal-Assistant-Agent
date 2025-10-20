"""
AI Personal Assistant Agent - Simple CLI Interface (Windows Compatible)
"""

import typer
from datetime import datetime, timedelta
from typing import Optional, List
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from models import Task, Note, TaskStatus, TaskPriority
from storage import StorageManager
from ai_service import AIService

# Initialize components
app = typer.Typer(help="AI Personal Assistant Agent - Your intelligent CLI companion")
console = Console()
storage = StorageManager()

# Initialize AI service (with error handling)
try:
    ai_service = AIService()
    ai_available = True
    console.print("AI service initialized successfully", style="green")
except Exception as e:
    console.print(f"Warning: AI service unavailable: {e}", style="yellow")
    ai_available = False


def format_task_status(status: TaskStatus) -> str:
    """Format task status."""
    return status.value.title()


def format_priority(priority: TaskPriority) -> str:
    """Format priority."""
    return priority.value.title()


def format_due_date(due_date: Optional[datetime]) -> str:
    """Format due date with urgency indicators."""
    if not due_date:
        return "No due date"
    
    now = datetime.now()
    if due_date < now:
        return f"{due_date.strftime('%Y-%m-%d')} (OVERDUE)"
    elif due_date <= now + timedelta(days=1):
        return f"{due_date.strftime('%Y-%m-%d')} (Due Soon)"
    else:
        return f"{due_date.strftime('%Y-%m-%d')}"


@app.command()
def add_task(
    title: str = typer.Argument(..., help="Task title"),
    description: Optional[str] = typer.Option(None, "--description", "-d", help="Task description"),
    priority: TaskPriority = typer.Option(TaskPriority.MEDIUM, "--priority", "-p", help="Task priority"),
    due: Optional[str] = typer.Option(None, "--due", help="Due date (YYYY-MM-DD)"),
    status: TaskStatus = typer.Option(TaskStatus.NOT_STARTED, "--status", "-s", help="Task status")
):
    """Add a new task."""
    # Parse due date
    due_date = None
    if due:
        try:
            due_date = datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            console.print("Error: Invalid date format. Use YYYY-MM-DD", style="red")
            raise typer.Exit(1)
    
    # Create task
    task = Task(
        title=title,
        description=description,
        priority=priority,
        due_date=due_date,
        status=status
    )
    
    # Use AI to suggest priority if not specified and AI is available
    if ai_available and priority == TaskPriority.MEDIUM:
        existing_tasks = storage.load_tasks()
        suggested_priority = ai_service.suggest_task_priority(title, description or "", existing_tasks)
        if suggested_priority != TaskPriority.MEDIUM:
            task.priority = suggested_priority
            console.print(f"AI suggested priority: {format_priority(suggested_priority)}", style="blue")
    
    # Save task
    saved_task = storage.save_task(task)
    
    # Display result
    console.print(f"Task added successfully!", style="green")
    console.print(f"ID: {saved_task.id}")
    console.print(f"Title: {saved_task.title}")
    console.print(f"Priority: {format_priority(saved_task.priority)}")
    console.print(f"Due: {format_due_date(saved_task.due_date)}")


@app.command()
def list_tasks(
    status: Optional[TaskStatus] = typer.Option(None, "--status", "-s", help="Filter by status"),
    priority: Optional[TaskPriority] = typer.Option(None, "--priority", "-p", help="Filter by priority"),
    overdue: bool = typer.Option(False, "--overdue", help="Show only overdue tasks")
):
    """List tasks with optional filters."""
    tasks = storage.load_tasks()
    
    # Apply filters
    if overdue:
        tasks = storage.get_overdue_tasks()
    elif status:
        tasks = [t for t in tasks if t.status == status]
    elif priority:
        tasks = [t for t in tasks if t.priority == priority]
    
    if not tasks:
        console.print("No tasks found.", style="yellow")
        return
    
    # Create table
    table = Table(title="Tasks", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=8)
    table.add_column("Title", min_width=20)
    table.add_column("Status", width=15)
    table.add_column("Priority", width=12)
    table.add_column("Due Date", width=20)
    table.add_column("Created", style="dim", width=12)
    
    # Sort tasks by priority and due date
    tasks.sort(key=lambda t: (
        t.priority == TaskPriority.HIGH,
        t.due_date or datetime.max,
        t.created_at
    ), reverse=True)
    
    for task in tasks:
        table.add_row(
            task.id[:8],
            task.title,
            format_task_status(task.status),
            format_priority(task.priority),
            format_due_date(task.due_date),
            task.created_at.strftime("%Y-%m-%d")
        )
    
    console.print(table)
    
    # Show statistics
    total = len(tasks)
    completed = len([t for t in tasks if t.status == TaskStatus.COMPLETED])
    in_progress = len([t for t in tasks if t.status == TaskStatus.IN_PROGRESS])
    overdue_count = len(storage.get_overdue_tasks())
    
    stats_text = f"Total: {total} | Completed: {completed} | In Progress: {in_progress}"
    if overdue_count > 0:
        stats_text += f" | Overdue: {overdue_count}"
    
    console.print(stats_text, style="dim")


@app.command()
def update_task(
    task_id: str = typer.Argument(..., help="Task ID"),
    title: Optional[str] = typer.Option(None, "--title", "-t", help="New title"),
    description: Optional[str] = typer.Option(None, "--description", "-d", help="New description"),
    status: Optional[TaskStatus] = typer.Option(None, "--status", "-s", help="New status"),
    priority: Optional[TaskPriority] = typer.Option(None, "--priority", "-p", help="New priority"),
    due: Optional[str] = typer.Option(None, "--due", help="New due date (YYYY-MM-DD)")
):
    """Update an existing task."""
    task = storage.get_task(task_id)
    if not task:
        console.print(f"Task with ID {task_id} not found.", style="red")
        raise typer.Exit(1)
    
    # Parse due date if provided
    due_date = None
    if due:
        try:
            due_date = datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            console.print("Error: Invalid date format. Use YYYY-MM-DD", style="red")
            raise typer.Exit(1)
    
    # Update task
    update_data = {}
    if title is not None:
        update_data['title'] = title
    if description is not None:
        update_data['description'] = description
    if status is not None:
        update_data['status'] = status
    if priority is not None:
        update_data['priority'] = priority
    if due_date is not None:
        update_data['due_date'] = due_date
    
    task.update(**update_data)
    storage.save_task(task)
    
    console.print(f"Task updated successfully!", style="green")
    console.print(f"{task.title} - {format_task_status(task.status)} - {format_priority(task.priority)}")


@app.command()
def delete_task(task_id: str = typer.Argument(..., help="Task ID")):
    """Delete a task."""
    if storage.delete_task(task_id):
        console.print(f"Task {task_id} deleted successfully!", style="green")
    else:
        console.print(f"Task with ID {task_id} not found.", style="red")
        raise typer.Exit(1)


@app.command()
def add_note(content: str = typer.Argument(..., help="Note content")):
    """Add a new note with AI analysis."""
    note = Note(content=content)
    
    # Use AI to analyze the note if available
    if ai_available:
        console.print("Analyzing note with AI...", style="blue")
        analysis = ai_service.summarize_note(content)
        
        note.update_analysis(
            summary=analysis.get("summary", ""),
            tags=analysis.get("tags", []),
            action_items=analysis.get("action_items", [])
        )
        
        # Find related tasks
        tasks = storage.load_tasks()
        related_task_ids = ai_service.find_related_tasks(content, tasks)
        note.related_task_ids = related_task_ids
        
        if related_task_ids:
            related_tasks = [storage.get_task(tid) for tid in related_task_ids if storage.get_task(tid)]
            task_names = [t.title for t in related_tasks]
            console.print(f"Related tasks: {', '.join(task_names)}", style="blue")
    
    # Save note
    saved_note = storage.save_note(note)
    
    # Display result
    console.print(f"Note added successfully!", style="green")
    console.print(f"ID: {saved_note.id}")
    
    if saved_note.summary:
        console.print(f"Summary: {saved_note.summary}")
    
    if saved_note.tags:
        tags_text = " ".join([f"#{tag}" for tag in saved_note.tags])
        console.print(f"Tags: {tags_text}")
    
    if saved_note.action_items:
        console.print("Action Items:")
        for item in saved_note.action_items:
            console.print(f"  - {item}")


@app.command()
def list_notes(
    search: Optional[str] = typer.Option(None, "--search", "-s", help="Search in notes")
):
    """List notes with optional search."""
    if search:
        notes = storage.search_notes(search)
        console.print(f"Found {len(notes)} notes matching '{search}'", style="blue")
    else:
        notes = storage.load_notes()
    
    if not notes:
        console.print("No notes found.", style="yellow")
        return
    
    # Sort by creation date (newest first)
    notes.sort(key=lambda n: n.created_at, reverse=True)
    
    for note in notes:
        # Create panel for each note
        panel_content = f"{note.content}"
        
        if note.summary:
            panel_content += f"\n\nSummary: {note.summary}"
        
        if note.tags:
            tags_text = " ".join([f"#{tag}" for tag in note.tags])
            panel_content += f"\n\nTags: {tags_text}"
        
        if note.action_items:
            panel_content += "\n\nAction Items:"
            for item in note.action_items:
                panel_content += f"\n  - {item}"
        
        panel = Panel(
            panel_content,
            title=f"Note {note.id[:8]} - {note.created_at.strftime('%Y-%m-%d %H:%M')}",
            border_style="blue"
        )
        console.print(panel)
        console.print()  # Add spacing between notes


@app.command()
def ask(question: str = typer.Argument(..., help="Question to ask the AI assistant")):
    """Ask the AI assistant a question about your tasks and notes."""
    if not ai_available:
        console.print("AI service not available.", style="red")
        raise typer.Exit(1)
    
    console.print(f"Thinking about: {question}", style="blue")
    
    tasks = storage.load_tasks()
    notes = storage.load_notes()
    
    answer = ai_service.answer_question(question, tasks, notes)
    
    panel = Panel(
        answer,
        title="AI Assistant Response",
        border_style="cyan"
    )
    console.print(panel)


@app.command()
def stats():
    """Show statistics about tasks and notes."""
    stats_data = storage.get_statistics()
    
    # Tasks statistics
    task_stats = stats_data['tasks']
    task_panel = Panel(
        f"Total Tasks: {task_stats['total']}\n"
        f"Completed: {task_stats['completed']}\n"
        f"In Progress: {task_stats['in_progress']}\n"
        f"Not Started: {task_stats['not_started']}\n"
        f"High Priority: {task_stats['high_priority']}\n"
        f"Overdue: {task_stats['overdue']}",
        title="Task Statistics",
        border_style="green"
    )
    
    # Notes statistics
    note_stats = stats_data['notes']
    note_panel = Panel(
        f"Total Notes: {note_stats['total']}\n"
        f"With AI Summary: {note_stats['with_summary']}\n"
        f"With Action Items: {note_stats['with_action_items']}",
        title="Note Statistics",
        border_style="blue"
    )
    
    console.print(task_panel)
    console.print()
    console.print(note_panel)


if __name__ == "__main__":
    app()
