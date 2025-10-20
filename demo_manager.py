"""
Demo Data Manager for AI Personal Assistant Agent
Allows users to load and remove demo data for testing and demonstrations.
"""

import os
import sys
import json
import shutil
from datetime import datetime, timedelta
from storage import StorageManager
from models import Task, Note, TaskStatus, TaskPriority

class DemoDataManager:
    """Manages demo data for the AI Personal Assistant Agent."""
    
    def __init__(self):
        self.storage = StorageManager()
        self.demo_data_dir = "demo_data"
        self.backup_dir = "demo_backup"
    
    def create_demo_data(self):
        """Create comprehensive demo data for testing."""
        print("Creating demo data...")
        
        # Create backup of existing data
        self._backup_existing_data()
        
        # Create demo tasks
        demo_tasks = [
            Task(
                title="Complete quarterly financial report",
                description="Analyze Q4 performance, prepare executive summary, and submit to management by end of week",
                priority=TaskPriority.HIGH,
                due_date=datetime.now() + timedelta(days=3),
                status=TaskStatus.IN_PROGRESS
            ),
            Task(
                title="Prepare client presentation slides",
                description="Create slides for the upcoming client meeting next week. Include project timeline and deliverables",
                priority=TaskPriority.MEDIUM,
                due_date=datetime.now() + timedelta(days=7),
                status=TaskStatus.NOT_STARTED
            ),
            Task(
                title="Review team performance metrics",
                description="Analyze team productivity data and provide feedback to team members",
                priority=TaskPriority.LOW,
                due_date=datetime.now() + timedelta(days=10),
                status=TaskStatus.NOT_STARTED
            ),
            Task(
                title="Update project documentation",
                description="Document recent changes to the system architecture and update API documentation",
                priority=TaskPriority.MEDIUM,
                due_date=datetime.now() - timedelta(days=2),  # Overdue
                status=TaskStatus.NOT_STARTED
            ),
            Task(
                title="Schedule team meeting",
                description="Plan and schedule the weekly team sync for next Monday",
                priority=TaskPriority.LOW,
                due_date=datetime.now() + timedelta(days=2),
                status=TaskStatus.NOT_STARTED
            ),
            Task(
                title="Complete AI integration testing",
                description="Test the new AI features and ensure all agents are working properly",
                priority=TaskPriority.HIGH,
                due_date=datetime.now() + timedelta(days=1),
                status=TaskStatus.NOT_STARTED
            )
        ]
        
        # Create demo notes
        demo_notes = [
            Note(
                content="Team meeting discussed the new project timeline. We need to accelerate the development phase by 2 weeks. The client is pushing for an earlier delivery date. Action items: 1) Review current sprint capacity 2) Identify potential bottlenecks 3) Schedule follow-up meeting with stakeholders 4) Update project timeline and communicate changes to the team"
            ),
            Note(
                content="Had a great conversation with the design team about the new UI mockups. They've incorporated all the feedback from last week's review. The color scheme looks much better now. Next steps: Get final approval from product manager and start implementation. Deadline is next Friday."
            ),
            Note(
                content="Budget review meeting: Q4 expenses are within limits but we need to be careful about Q1. The marketing campaign cost more than expected. Need to reallocate some funds from the development budget. Deadline for budget adjustments is next Friday. Need to discuss with finance team."
            ),
            Note(
                content="Client feedback on the prototype was very positive. They love the new features and want to move forward with the full implementation. However, they requested some changes to the user interface. Need to prioritize these changes and update the development timeline accordingly."
            ),
            Note(
                content="AI integration testing completed successfully. All agents are working properly and the multi-agent system is functioning as expected. The Gemini API integration is working well and providing good insights. Next steps: 1) Document the testing results 2) Prepare demo for stakeholders 3) Plan production deployment"
            )
        ]
        
        # Save demo tasks
        for task in demo_tasks:
            self.storage.save_task(task)
            print(f"Created task: {task.title}")
        
        # Save demo notes
        for note in demo_notes:
            self.storage.save_note(note)
            print(f"Created note: {note.content[:50]}...")
        
        print(f"\nDemo data created successfully!")
        print(f"Tasks: {len(demo_tasks)}")
        print(f"Notes: {len(demo_notes)}")
        
        return True
    
    def remove_demo_data(self):
        """Remove all demo data and restore original data if available."""
        print("Removing demo data...")
        
        # Check if backup exists
        if os.path.exists(self.backup_dir):
            print("Restoring original data from backup...")
            self._restore_from_backup()
        else:
            print("No backup found, clearing all data...")
            self._clear_all_data()
        
        print("Demo data removed successfully!")
        return True
    
    def show_demo_status(self):
        """Show current demo data status."""
        tasks = self.storage.load_tasks()
        notes = self.storage.load_notes()
        
        print("Current Data Status:")
        print("=" * 30)
        print(f"Tasks: {len(tasks)}")
        print(f"Notes: {len(notes)}")
        
        if tasks:
            print("\nCurrent Tasks:")
            for i, task in enumerate(tasks[:5], 1):  # Show first 5
                status_text = "[COMPLETED]" if task.status == TaskStatus.COMPLETED else "[IN_PROGRESS]" if task.status == TaskStatus.IN_PROGRESS else "[NOT_STARTED]"
                priority_text = "[HIGH]" if task.priority == TaskPriority.HIGH else "[MEDIUM]" if task.priority == TaskPriority.MEDIUM else "[LOW]"
                print(f"  {i}. {status_text} {priority_text} {task.title}")
        
        if notes:
            print("\nCurrent Notes:")
            for i, note in enumerate(notes[:3], 1):  # Show first 3
                print(f"  {i}. {note.content[:60]}...")
        
        # Check if backup exists
        if os.path.exists(self.backup_dir):
            print(f"\nBackup available: {self.backup_dir}")
        else:
            print("\nNo backup available")
    
    def _backup_existing_data(self):
        """Create backup of existing data."""
        if os.path.exists("data"):
            if not os.path.exists(self.backup_dir):
                os.makedirs(self.backup_dir)
            
            # Copy data files to backup
            for file in ["tasks.json", "notes.json", "memory.json"]:
                src = os.path.join("data", file)
                dst = os.path.join(self.backup_dir, file)
                if os.path.exists(src):
                    shutil.copy2(src, dst)
                    print(f"Backed up: {file}")
    
    def _restore_from_backup(self):
        """Restore data from backup."""
        if os.path.exists(self.backup_dir):
            # Ensure data directory exists
            if not os.path.exists("data"):
                os.makedirs("data")
            
            # Copy backup files to data directory
            for file in ["tasks.json", "notes.json", "memory.json"]:
                src = os.path.join(self.backup_dir, file)
                dst = os.path.join("data", file)
                if os.path.exists(src):
                    shutil.copy2(src, dst)
                    print(f"Restored: {file}")
                else:
                    # Create empty file if backup doesn't exist
                    with open(dst, 'w') as f:
                        json.dump([], f)
    
    def _clear_all_data(self):
        """Clear all data."""
        if os.path.exists("data"):
            for file in ["tasks.json", "notes.json", "memory.json"]:
                file_path = os.path.join("data", file)
                if os.path.exists(file_path):
                    with open(file_path, 'w') as f:
                        json.dump([], f)
                    print(f"Cleared: {file}")
    
    def cleanup_backup(self):
        """Remove backup directory."""
        if os.path.exists(self.backup_dir):
            shutil.rmtree(self.backup_dir)
            print("Backup directory removed")
        else:
            print("No backup directory to remove")

def main():
    """Main function for demo data management."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Demo Data Manager for AI Personal Assistant")
    parser.add_argument("action", choices=["create", "remove", "status", "cleanup"], 
                       help="Action to perform")
    
    args = parser.parse_args()
    
    manager = DemoDataManager()
    
    print("AI Personal Assistant - Demo Data Manager")
    print("=" * 50)
    
    if args.action == "create":
        print("Creating demo data...")
        if manager.create_demo_data():
            print("\nDemo data created successfully!")
            print("You can now test the multi-agent system with sample data.")
            print("Run: python multi_agent_assistant.py --help")
    
    elif args.action == "remove":
        print("Removing demo data...")
        if manager.remove_demo_data():
            print("\nDemo data removed successfully!")
            print("Original data has been restored (if backup was available).")
    
    elif args.action == "status":
        manager.show_demo_status()
    
    elif args.action == "cleanup":
        print("Cleaning up backup files...")
        manager.cleanup_backup()
        print("Cleanup completed!")

if __name__ == "__main__":
    main()
