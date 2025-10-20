"""
Multi-Agent AI Personal Assistant - Demo Script
Demonstrates the capabilities of multiple specialized AI agents working together.
"""

import os
import sys
from datetime import datetime, timedelta
from storage import StorageManager
from models import Task, Note, TaskStatus, TaskPriority
from agents import AgentCoordinator, TaskManagementAgent, NotesAnalysisAgent, SchedulingAgent, InsightsAgent

def create_demo_data():
    """Create sample data for demonstration."""
    print("Creating demo data...")
    
    storage = StorageManager("demo_data")
    
    # Create sample tasks
    tasks = [
        Task(
            title="Complete quarterly financial report",
            description="Analyze Q4 performance and prepare executive summary",
            priority=TaskPriority.HIGH,
            due_date=datetime.now() + timedelta(days=2),
            status=TaskStatus.IN_PROGRESS
        ),
        Task(
            title="Prepare client presentation slides",
            description="Create slides for the upcoming client meeting",
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now() + timedelta(days=5),
            status=TaskStatus.NOT_STARTED
        ),
        Task(
            title="Review team performance metrics",
            description="Analyze team productivity and provide feedback",
            priority=TaskPriority.LOW,
            due_date=datetime.now() + timedelta(days=7),
            status=TaskStatus.NOT_STARTED
        ),
        Task(
            title="Update project documentation",
            description="Document recent changes to the system architecture",
            priority=TaskPriority.MEDIUM,
            due_date=datetime.now() - timedelta(days=1),  # Overdue
            status=TaskStatus.NOT_STARTED
        ),
        Task(
            title="Schedule team meeting",
            description="Plan and schedule the weekly team sync",
            priority=TaskPriority.LOW,
            due_date=datetime.now() + timedelta(days=1),
            status=TaskStatus.NOT_STARTED
        )
    ]
    
    # Save tasks
    for task in tasks:
        storage.save_task(task)
        print(f"Created task: {task.title}")
    
    # Create sample notes
    notes = [
        Note(
            content="Team meeting discussed the new project timeline. We need to accelerate the development phase by 2 weeks. The client is pushing for an earlier delivery date. Action items: 1) Review current sprint capacity 2) Identify potential bottlenecks 3) Schedule follow-up meeting with stakeholders 4) Update project timeline"
        ),
        Note(
            content="Had a great conversation with the design team about the new UI mockups. They've incorporated all the feedback from last week's review. The color scheme looks much better now. Next steps: Get final approval from product manager and start implementation. Deadline is next Friday."
        ),
        Note(
            content="Budget review meeting: Q4 expenses are within limits but we need to be careful about Q1. The marketing campaign cost more than expected. Need to reallocate some funds from the development budget. Deadline for budget adjustments is next Friday. Need to discuss with finance team."
        ),
        Note(
            content="Client feedback on the prototype was very positive. They love the new features and want to move forward with the full implementation. However, they requested some changes to the user interface. Need to prioritize these changes and update the development timeline accordingly."
        )
    ]
    
    # Save notes
    for note in notes:
        storage.save_note(note)
        print(f"Created note: {note.content[:50]}...")
    
    print(f"Demo data created: {len(tasks)} tasks and {len(notes)} notes")
    return storage

def demonstrate_agents(storage):
    """Demonstrate the capabilities of each agent."""
    print("\n" + "="*60)
    print("MULTI-AGENT SYSTEM DEMONSTRATION")
    print("="*60)
    
    # Initialize agents
    coordinator = AgentCoordinator(storage, None)  # No AI service for demo
    
    task_agent = coordinator.agents["task_manager"]
    notes_agent = coordinator.agents["notes_analyzer"]
    scheduler_agent = coordinator.agents["scheduler"]
    insights_agent = coordinator.agents["insights_generator"]
    
    # Demo 1: Task Management Agent
    print("\n1. TASK MANAGEMENT AGENT")
    print("-" * 30)
    
    tasks = storage.load_tasks()
    if tasks:
        # Analyze a specific task
        task_analysis = task_agent.process(tasks[0])
        print(f"Analyzing task: {tasks[0].title}")
        print(f"Urgency Score: {task_analysis.get('urgency_score', 'N/A')}")
        print(f"Complexity Score: {task_analysis.get('complexity_score', 'N/A')}")
        if task_analysis.get('recommendations'):
            print("Recommendations:")
            for rec in task_analysis['recommendations']:
                print(f"  • {rec}")
    
    # Demo 2: Notes Analysis Agent
    print("\n2. NOTES ANALYSIS AGENT")
    print("-" * 30)
    
    notes = storage.load_notes()
    if notes:
        # Analyze note collection
        notes_analysis = notes_agent.process(notes)
        print(f"Analyzed {len(notes)} notes")
        if notes_analysis.get('common_themes'):
            print("Common themes found:")
            for theme in notes_analysis['common_themes'][:3]:  # Show first 3
                print(f"  • {theme}")
    
    # Demo 3: Scheduling Agent
    print("\n3. SCHEDULING AGENT")
    print("-" * 30)
    
    if tasks:
        schedule_result = scheduler_agent.process(tasks)
        print("Generated optimal schedule:")
        if schedule_result.get('schedule'):
            for item in schedule_result['schedule'][:3]:  # Show first 3
                print(f"  • {item['task_title']} - {item['estimated_duration_hours']:.1f}h - Urgency: {item['urgency_score']:.2f}")
        
        if schedule_result.get('total_estimated_hours'):
            print(f"Total estimated time: {schedule_result['total_estimated_hours']:.1f} hours")
    
    # Demo 4: Insights Agent
    print("\n4. INSIGHTS AGENT")
    print("-" * 30)
    
    insights_result = insights_agent.process("Generate productivity insights")
    if insights_result.get('insights'):
        print("Key insights:")
        for insight in insights_result['insights'][:3]:  # Show first 3
            print(f"  • {insight}")
    
    if insights_result.get('recommendations'):
        print("Recommendations:")
        for rec in insights_result['recommendations'][:3]:  # Show first 3
            print(f"  • {rec}")
    
    # Demo 5: Multi-Agent Coordination
    print("\n5. MULTI-AGENT COORDINATION")
    print("-" * 30)
    
    # Test coordinator with a complex request
    complex_request = "I need to prioritize my work for the next week and understand what's most urgent"
    coordinator_result = coordinator.process_request(complex_request)
    
    print(f"Processed request: {complex_request}")
    print(f"Agents consulted: {coordinator_result.get('agents_consulted', [])}")
    print(f"Results from {len(coordinator_result.get('results', {}))} agents")

def demonstrate_cli_commands():
    """Show example CLI commands for the multi-agent system."""
    print("\n" + "="*60)
    print("MULTI-AGENT CLI COMMANDS")
    print("="*60)
    
    commands = [
        "# Show all available agents",
        "python multi_agent_assistant.py agents",
        "",
        "# Ask a question to multiple agents",
        'python multi_agent_assistant.py ask "What should I focus on today?"',
        "",
        "# Add a task with AI analysis",
        'python multi_agent_assistant.py add-task "Finish project report" --priority high',
        "",
        "# List tasks with AI analysis",
        "python multi_agent_assistant.py list-tasks --analyze",
        "",
        "# Get AI-generated schedule",
        "python multi_agent_assistant.py schedule",
        "",
        "# Add a note with multi-agent analysis",
        'python multi_agent_assistant.py add-note "Team meeting discussed new timeline"',
        "",
        "# Get AI insights and recommendations",
        "python multi_agent_assistant.py insights",
        "",
        "# Analyze all notes for patterns",
        "python multi_agent_assistant.py analyze-notes",
        "",
        "# Show agent communication log",
        "python multi_agent_assistant.py agent-log",
        "",
        "# Ask specific agents only",
        'python multi_agent_assistant.py ask "Schedule my tasks" --agents "scheduler,task_manager"'
    ]
    
    for command in commands:
        if command.startswith("#"):
            print(f"\033[36m{command}\033[0m")  # Cyan for comments
        elif command.startswith("python"):
            print(f"\033[32m{command}\033[0m")  # Green for commands
        else:
            print(command)

def show_agent_capabilities():
    """Show detailed capabilities of each agent."""
    print("\n" + "="*60)
    print("AGENT CAPABILITIES")
    print("="*60)
    
    capabilities = {
        "Task Management Agent": [
            "Task analysis and prioritization",
            "Urgency and complexity scoring",
            "Deadline management",
            "Task recommendations",
            "Priority suggestions based on context"
        ],
        "Notes Analysis Agent": [
            "Note content analysis",
            "Theme and topic extraction",
            "Action item detection",
            "Sentiment analysis",
            "Pattern recognition across notes",
            "Collection analysis for insights"
        ],
        "Scheduling Agent": [
            "Optimal schedule generation",
            "Time estimation for tasks",
            "Workload balancing",
            "Deadline analysis",
            "Priority-based scheduling",
            "Urgency calculations"
        ],
        "Insights Agent": [
            "Productivity insights",
            "Strategic recommendations",
            "Risk assessment",
            "Opportunity identification",
            "Performance analysis",
            "Goal alignment suggestions"
        ],
        "Agent Coordinator": [
            "Multi-agent request routing",
            "Result combination and synthesis",
            "Inter-agent communication",
            "Context sharing between agents",
            "Communication logging"
        ]
    }
    
    for agent_name, agent_caps in capabilities.items():
        print(f"\n{agent_name}:")
        print("-" * len(agent_name))
        for cap in agent_caps:
            print(f"  • {cap}")

def main():
    """Main demonstration function."""
    print("MULTI-AGENT AI PERSONAL ASSISTANT DEMO")
    print("=" * 60)
    
    try:
        # Create demo data
        storage = create_demo_data()
        
        # Demonstrate agent capabilities
        demonstrate_agents(storage)
        
        # Show agent capabilities
        show_agent_capabilities()
        
        # Show CLI commands
        demonstrate_cli_commands()
        
        print("\n" + "="*60)
        print("DEMO COMPLETED")
        print("="*60)
        print("\nTo try the multi-agent system:")
        print("1. Run: python multi_agent_assistant.py --help")
        print("2. Try: python multi_agent_assistant.py agents")
        print("3. Ask: python multi_agent_assistant.py ask 'What should I do today?'")
        print("\nTo clean up demo data, delete the 'demo_data' folder.")
        
    except Exception as e:
        print(f"Demo failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
