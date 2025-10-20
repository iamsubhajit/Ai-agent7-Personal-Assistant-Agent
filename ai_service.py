"""
AI service for the Personal Assistant Agent using Gemini API.
"""

# Import configuration first to suppress warnings
from config import GEMINI_API_KEY, GEMINI_MODEL, AI_REQUEST_TIMEOUT, AI_MAX_RETRIES

import os
import google.generativeai as genai
from typing import List, Dict, Optional
from dotenv import load_dotenv
from models import Task, Note, TaskPriority, TaskStatus
from datetime import datetime, timedelta

# Load environment variables
load_dotenv()


class AIService:
    """AI service using Gemini API for intelligent features."""
    
    def __init__(self):
        """Initialize AI service with Gemini API."""
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in configuration")
        
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(GEMINI_MODEL)
        self.model_name = GEMINI_MODEL
    
    def summarize_note(self, note_content: str) -> Dict[str, any]:
        """Summarize a note and extract key information."""
        prompt = f"""
        Analyze the following note and provide:
        1. A concise summary (2-3 sentences)
        2. Relevant tags (3-5 tags)
        3. Any actionable items or deadlines mentioned
        
        Note content: "{note_content}"
        
        Respond in this JSON format:
        {{
            "summary": "Brief summary here",
            "tags": ["tag1", "tag2", "tag3"],
            "action_items": ["action1", "action2"]
        }}
        """
        
        try:
            response = self.model.generate_content(prompt)
            # Parse the response (this is a simplified version)
            # In a real implementation, you'd want more robust JSON parsing
            return self._parse_ai_response(response.text)
        except Exception as e:
            print(f"Error in AI summarization: {e}")
            return {
                "summary": "Unable to generate summary",
                "tags": [],
                "action_items": []
            }
    
    def analyze_tasks(self, tasks: List[Task]) -> Dict[str, any]:
        """Analyze tasks and provide insights."""
        if not tasks:
            return {"insights": "No tasks to analyze", "recommendations": []}
        
        # Prepare task data for analysis
        task_data = []
        for task in tasks:
            task_data.append({
                "title": task.title,
                "priority": task.priority,
                "status": task.status,
                "due_date": task.due_date.isoformat() if task.due_date else None,
                "description": task.description
            })
        
        prompt = f"""
        Analyze the following tasks and provide:
        1. Key insights about workload and priorities
        2. Recommendations for what to focus on next
        3. Any potential issues or concerns
        
        Tasks: {task_data}
        
        Current date: {datetime.now().isoformat()}
        
        Respond in this JSON format:
        {{
            "insights": "Key insights about the task list",
            "recommendations": ["recommendation1", "recommendation2"],
            "concerns": ["concern1", "concern2"]
        }}
        """
        
        try:
            response = self.model.generate_content(prompt)
            return self._parse_ai_response(response.text)
        except Exception as e:
            print(f"Error in task analysis: {e}")
            return {
                "insights": "Unable to analyze tasks",
                "recommendations": [],
                "concerns": []
            }
    
    def answer_question(self, question: str, tasks: List[Task], notes: List[Note]) -> str:
        """Answer user questions based on stored data."""
        # Prepare context
        task_context = []
        for task in tasks:
            task_context.append(f"- {task.title} ({task.status}, {task.priority})")
        
        note_context = []
        for note in notes[-10:]:  # Last 10 notes for context
            note_context.append(f"- {note.content[:100]}...")
        
        prompt = f"""
        Based on the following tasks and notes, answer the user's question.
        
        Tasks:
        {chr(10).join(task_context)}
        
        Recent Notes:
        {chr(10).join(note_context)}
        
        User Question: "{question}"
        
        Provide a helpful, specific answer based on the available data. If you need more information, say so.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error answering question: {e}"
    
    def suggest_task_priority(self, task_title: str, task_description: str = "", existing_tasks: List[Task] = None) -> TaskPriority:
        """Suggest priority for a new task based on context."""
        if not existing_tasks:
            existing_tasks = []
        
        existing_context = []
        for task in existing_tasks[-5:]:  # Last 5 tasks for context
            existing_context.append(f"- {task.title} ({task.priority})")
        
        prompt = f"""
        Based on the following existing tasks, suggest a priority (low, medium, high) for this new task:
        
        Existing tasks:
        {chr(10).join(existing_context)}
        
        New task: "{task_title}"
        Description: "{task_description}"
        
        Consider:
        - Urgency and importance
        - Current workload
        - Deadlines
        
        Respond with just: low, medium, or high
        """
        
        try:
            response = self.model.generate_content(prompt)
            priority_text = response.text.strip().lower()
            
            if "high" in priority_text:
                return TaskPriority.HIGH
            elif "low" in priority_text:
                return TaskPriority.LOW
            else:
                return TaskPriority.MEDIUM
        except Exception as e:
            print(f"Error suggesting priority: {e}")
            return TaskPriority.MEDIUM
    
    def find_related_tasks(self, note_content: str, tasks: List[Task]) -> List[str]:
        """Find tasks related to a note."""
        if not tasks:
            return []
        
        task_list = []
        for task in tasks:
            task_list.append(f"- {task.title}: {task.description or 'No description'}")
        
        prompt = f"""
        Find tasks that might be related to this note. Return the task titles that are relevant.
        
        Note: "{note_content}"
        
        Available tasks:
        {chr(10).join(task_list)}
        
        Respond with a JSON array of related task titles, or empty array if none are related:
        ["task1", "task2"]
        """
        
        try:
            response = self.model.generate_content(prompt)
            # This is simplified - in practice you'd want better JSON parsing
            return self._parse_task_relationships(response.text, tasks)
        except Exception as e:
            print(f"Error finding related tasks: {e}")
            return []
    
    def _parse_ai_response(self, response: str) -> Dict[str, any]:
        """Parse AI response into structured data."""
        # This is a simplified parser - in practice you'd want more robust JSON parsing
        try:
            # Try to extract JSON from the response
            import json
            import re
            
            # Look for JSON in the response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        
        # Fallback parsing
        return {
            "summary": response[:200] + "..." if len(response) > 200 else response,
            "tags": [],
            "action_items": []
        }
    
    def _parse_task_relationships(self, response: str, tasks: List[Task]) -> List[str]:
        """Parse task relationship response."""
        try:
            import json
            import re
            
            # Look for JSON array in the response
            json_match = re.search(r'\[.*\]', response, re.DOTALL)
            if json_match:
                task_titles = json.loads(json_match.group())
                # Convert titles to task IDs
                task_ids = []
                for title in task_titles:
                    matching_task = next((t for t in tasks if t.title.lower() == title.lower()), None)
                    if matching_task:
                        task_ids.append(matching_task.id)
                return task_ids
        except:
            pass
        
        return []
