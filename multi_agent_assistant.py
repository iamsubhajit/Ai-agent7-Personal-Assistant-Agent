"""
Multi-Agent AI Personal Assistant - CLI Interface
Multiple specialized AI agents work together to help the user.
"""

# Import configuration first to suppress warnings
import config

import typer
from datetime import datetime, timedelta
from typing import Optional, List
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.columns import Columns
from rich.align import Align

from models import Task, Note, TaskStatus, TaskPriority
from storage import StorageManager
from ai_service import AIService
from agents import AgentCoordinator, TaskManagementAgent, NotesAnalysisAgent, SchedulingAgent, InsightsAgent

# Initialize components
app = typer.Typer(help="Multi-Agent AI Personal Assistant - Multiple specialized AI agents")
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
    ai_service = None

# Initialize agent coordinator
coordinator = AgentCoordinator(storage, ai_service)

# Get individual agents for direct access
task_agent = coordinator.agents["task_manager"]
notes_agent = coordinator.agents["notes_analyzer"]
scheduler_agent = coordinator.agents["scheduler"]
insights_agent = coordinator.agents["insights_generator"]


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
def agents():
    """Show information about all available agents."""
    status = coordinator.get_agent_status()
    
    console.print("Multi-Agent System Status", style="bold blue")
    console.print("=" * 50)
    
    for agent_name, agent_info in status.items():
        panel_content = f"""
Name: {agent_info['name']}
Description: {agent_info['description']}
Capabilities: {', '.join(agent_info['capabilities'])}
Last Activity: {agent_info['last_activity']}
Memory Items: {agent_info['memory_size']}
        """
        
        panel = Panel(
            panel_content.strip(),
            title=f"Agent: {agent_name.title()}",
            border_style="blue"
        )
        console.print(panel)
        console.print()


@app.command()
def ask(
    question: str = typer.Argument(..., help="Question to ask the multi-agent system"),
    agents: Optional[str] = typer.Option(None, "--agents", help="Specific agents to consult (comma-separated)")
):
    """Ask a question to the multi-agent system."""
    console.print(f"Processing question with multiple agents: {question}", style="blue")
    
    # Determine which agents to use
    if agents:
        agent_list = [a.strip() for a in agents.split(",")]
        # Filter to only use specified agents
        context = {"specified_agents": agent_list}
    else:
        context = {}
    
    # Process with coordinator
    result = coordinator.process_request(question, context)
    
    # Display results
    console.print("\nMulti-Agent Analysis Results", style="bold green")
    console.print("=" * 50)
    
    # Show summary
    if "summary" in result:
        summary_panel = Panel(
            result["summary"],
            title="Combined Agent Summary",
            border_style="green"
        )
        console.print(summary_panel)
        console.print()
    
    # Show individual agent results
    if "results" in result:
        console.print("Individual Agent Results:", style="bold yellow")
        
        for agent_name, agent_result in result["results"].items():
            if "error" not in agent_result:
                agent_panel = Panel(
                    str(agent_result)[:500] + "..." if len(str(agent_result)) > 500 else str(agent_result),
                    title=f"{agent_name.replace('_', ' ').title()} Agent",
                    border_style="yellow"
                )
                console.print(agent_panel)
                console.print()


@app.command()
def add_task(
    title: str = typer.Argument(..., help="Task title"),
    description: Optional[str] = typer.Option(None, "--description", "-d", help="Task description"),
    priority: TaskPriority = typer.Option(TaskPriority.MEDIUM, "--priority", "-p", help="Task priority"),
    due: Optional[str] = typer.Option(None, "--due", help="Due date (YYYY-MM-DD)"),
    status: TaskStatus = typer.Option(TaskStatus.NOT_STARTED, "--status", "-s", help="Task status")
):
    """Add a new task with multi-agent analysis."""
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
    
    # Save task
    saved_task = storage.save_task(task)
    
    # Analyze with task agent
    console.print("Analyzing task with AI agents...", style="blue")
    task_analysis = task_agent.process(saved_task)
    
    # Get scheduling insights
    schedule_analysis = scheduler_agent.process([saved_task])
    
    # Display results
    console.print(f"Task added successfully!", style="green")
    console.print(f"ID: {saved_task.id}")
    console.print(f"Title: {saved_task.title}")
    console.print(f"Priority: {format_priority(saved_task.priority)}")
    console.print(f"Due: {format_due_date(saved_task.due_date)}")
    
    # Show agent insights
    if "urgency_score" in task_analysis:
        console.print(f"Urgency Score: {task_analysis['urgency_score']:.2f}", style="cyan")
    
    if "recommendations" in task_analysis and task_analysis["recommendations"]:
        console.print("Agent Recommendations:", style="yellow")
        for rec in task_analysis["recommendations"]:
            console.print(f"  • {rec}")


@app.command()
def list_tasks(
    status: Optional[TaskStatus] = typer.Option(None, "--status", "-s", help="Filter by status"),
    priority: Optional[TaskPriority] = typer.Option(None, "--priority", "-p", help="Filter by priority"),
    overdue: bool = typer.Option(False, "--overdue", help="Show only overdue tasks"),
    analyze: bool = typer.Option(False, "--analyze", help="Show AI analysis of tasks")
):
    """List tasks with optional AI analysis."""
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
    
    if analyze:
        table.add_column("Urgency", width=10)
        table.add_column("Complexity", width=12)
    
    # Sort tasks by priority and due date
    tasks.sort(key=lambda t: (
        t.priority == TaskPriority.HIGH,
        t.due_date or datetime.max,
        t.created_at
    ), reverse=True)
    
    for task in tasks:
        row_data = [
            task.id[:8],
            task.title,
            format_task_status(task.status),
            format_priority(task.priority),
            format_due_date(task.due_date),
            task.created_at.strftime("%Y-%m-%d")
        ]
        
        if analyze:
            # Get AI analysis
            analysis = task_agent.process(task)
            urgency = f"{analysis.get('urgency_score', 0):.2f}" if 'urgency_score' in analysis else "N/A"
            complexity = f"{analysis.get('complexity_score', 0):.2f}" if 'complexity_score' in analysis else "N/A"
            row_data.extend([urgency, complexity])
        
        table.add_row(*row_data)
    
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
def schedule():
    """Get AI-generated schedule recommendations."""
    tasks = storage.load_tasks()
    
    if not tasks:
        console.print("No tasks to schedule.", style="yellow")
        return
    
    console.print("Generating optimal schedule with AI agents...", style="blue")
    
    # Get schedule from scheduler agent
    schedule_result = scheduler_agent.process(tasks)
    
    if "error" in schedule_result:
        console.print(f"Error generating schedule: {schedule_result['error']}", style="red")
        return
    
    # Display schedule
    console.print("AI-Generated Schedule", style="bold green")
    console.print("=" * 50)
    
    if "schedule" in schedule_result:
        schedule_table = Table(title="Recommended Schedule", show_header=True, header_style="bold cyan")
        schedule_table.add_column("Task", min_width=25)
        schedule_table.add_column("Priority", width=10)
        schedule_table.add_column("Due Date", width=15)
        schedule_table.add_column("Est. Hours", width=12)
        schedule_table.add_column("Urgency", width=10)
        
        for item in schedule_result["schedule"]:
            schedule_table.add_row(
                item["task_title"],
                item["priority"].title(),
                item["due_date"][:10] if item["due_date"] else "No deadline",
                f"{item['estimated_duration_hours']:.1f}h",
                f"{item['urgency_score']:.2f}"
            )
        
        console.print(schedule_table)
        
        # Show summary
        if "total_estimated_hours" in schedule_result:
            total_hours = schedule_result["total_estimated_hours"]
            console.print(f"\nTotal estimated time: {total_hours:.1f} hours", style="cyan")
            console.print(f"Tasks scheduled: {schedule_result.get('tasks_scheduled', 0)}", style="cyan")


@app.command()
def add_note(content: str = typer.Argument(..., help="Note content")):
    """Add a new note with multi-agent analysis."""
    note = Note(content=content)
    
    # Analyze with notes agent
    console.print("Analyzing note with AI agents...", style="blue")
    note_analysis = notes_agent.process(content)
    
    # Update note with analysis results
    if "error" not in note_analysis:
        note.update_analysis(
            summary=note_analysis.get("themes", [""])[0] if note_analysis.get("themes") else "",
            tags=note_analysis.get("themes", []),
            action_items=note_analysis.get("action_items", [])
        )
    
    # Save note
    saved_note = storage.save_note(note)
    
    # Display results
    console.print(f"Note added successfully!", style="green")
    console.print(f"ID: {saved_note.id}")
    
    # Show agent analysis
    if "error" not in note_analysis:
        if note_analysis.get("themes"):
            console.print(f"Themes: {', '.join(note_analysis['themes'])}", style="cyan")
        
        if note_analysis.get("action_items"):
            console.print("Action Items Detected:", style="yellow")
            for item in note_analysis["action_items"]:
                console.print(f"  • {item}")
        
        if note_analysis.get("sentiment"):
            console.print(f"Sentiment: {note_analysis['sentiment']}", style="cyan")
        
        if note_analysis.get("urgency"):
            console.print(f"Urgency Level: {note_analysis['urgency']}", style="cyan")


@app.command()
def insights():
    """Get AI-generated insights and recommendations."""
    console.print("Generating insights with AI agents...", style="blue")
    
    # Get insights from insights agent - use general insights if AI not available
    if ai_available:
        insights_result = insights_agent.process("Generate general insights about productivity and tasks")
    else:
        # Use general insights method that doesn't require AI
        insights_result = insights_agent._generate_general_insights()
    
    if "error" in insights_result:
        console.print(f"Error generating insights: {insights_result['error']}", style="red")
        return
    
    # Display insights
    console.print("AI-Generated Insights", style="bold green")
    console.print("=" * 50)
    
    if "insights" in insights_result and insights_result["insights"]:
        insights_panel = Panel(
            "\n".join([f"• {insight}" for insight in insights_result["insights"]]),
            title="Key Insights",
            border_style="green"
        )
        console.print(insights_panel)
        console.print()
    
    if "recommendations" in insights_result and insights_result["recommendations"]:
        recommendations_panel = Panel(
            "\n".join([f"• {rec}" for rec in insights_result["recommendations"]]),
            title="Recommendations",
            border_style="yellow"
        )
        console.print(recommendations_panel)
        console.print()
    
    if "statistics" in insights_result:
        stats = insights_result["statistics"]
        stats_panel = Panel(
            f"Total Tasks: {stats.get('total_tasks', 0)}\n"
            f"Completed: {stats.get('completed_tasks', 0)}\n"
            f"Overdue: {stats.get('overdue_tasks', 0)}\n"
            f"High Priority: {stats.get('high_priority_tasks', 0)}\n"
            f"Total Notes: {stats.get('total_notes', 0)}",
            title="Current Statistics",
            border_style="blue"
        )
        console.print(stats_panel)


@app.command()
def analyze_notes():
    """Analyze all notes for patterns and insights."""
    notes = storage.load_notes()
    
    if not notes:
        console.print("No notes to analyze.", style="yellow")
        return
    
    console.print(f"Analyzing {len(notes)} notes with AI agents...", style="blue")
    
    # Analyze note collection
    analysis_result = notes_agent.process(notes)
    
    if "error" in analysis_result:
        console.print(f"Error analyzing notes: {analysis_result['error']}", style="red")
        return
    
    # Display analysis
    console.print("Notes Analysis Results", style="bold green")
    console.print("=" * 50)
    
    if "common_themes" in analysis_result and analysis_result["common_themes"]:
        themes_panel = Panel(
            "\n".join([f"• {theme}" for theme in analysis_result["common_themes"]]),
            title="Common Themes",
            border_style="green"
        )
        console.print(themes_panel)
        console.print()
    
    if "recurring_topics" in analysis_result and analysis_result["recurring_topics"]:
        topics_panel = Panel(
            "\n".join([f"• {topic}" for topic in analysis_result["recurring_topics"]]),
            title="Recurring Topics",
            border_style="yellow"
        )
        console.print(topics_panel)
        console.print()
    
    if "trends" in analysis_result and analysis_result["trends"]:
        trends_panel = Panel(
            "\n".join([f"• {trend}" for trend in analysis_result["trends"]]),
            title="Identified Trends",
            border_style="cyan"
        )
        console.print(trends_panel)
        console.print()
    
    console.print(f"Analysis completed for {analysis_result.get('total_notes_analyzed', 0)} notes", style="dim")


@app.command()
def agent_log(limit: int = typer.Option(10, "--limit", "-l", help="Number of log entries to show")):
    """Show recent agent communication log."""
    log_entries = coordinator.get_communication_log(limit)
    
    if not log_entries:
        console.print("No communication log entries.", style="yellow")
        return
    
    console.print(f"Recent Agent Communication Log (Last {limit} entries)", style="bold blue")
    console.print("=" * 60)
    
    for entry in reversed(log_entries):  # Show newest first
        timestamp = entry["timestamp"].strftime("%Y-%m-%d %H:%M:%S")
        agent = entry["agent"]
        request = entry["request"][:50] + "..." if len(entry["request"]) > 50 else entry["request"]
        
        log_panel = Panel(
            f"Request: {request}\nAgent: {agent}\nResult: {str(entry['result'])[:100]}...",
            title=f"Log Entry - {timestamp}",
            border_style="blue"
        )
        console.print(log_panel)
        console.print()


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


if __name__ == "__main__":
    app()
