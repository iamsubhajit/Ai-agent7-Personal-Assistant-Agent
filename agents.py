"""
Multi-Agent System for AI Personal Assistant
Each agent has specialized capabilities and can communicate with others.
"""

# Import configuration first to suppress warnings
import config

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from models import Task, Note, TaskStatus, TaskPriority
from storage import StorageManager
from ai_service import AIService
import json


class BaseAgent(ABC):
    """Base class for all agents in the system."""
    
    def __init__(self, name: str, description: str, storage: StorageManager, ai_service: AIService):
        self.name = name
        self.description = description
        self.storage = storage
        self.ai_service = ai_service
        self.memory = {}
        self.last_activity = datetime.now()
    
    @abstractmethod
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process input and return results."""
        pass
    
    @abstractmethod
    def get_capabilities(self) -> List[str]:
        """Return list of agent capabilities."""
        pass
    
    def update_memory(self, key: str, value: Any):
        """Update agent memory."""
        self.memory[key] = value
        self.last_activity = datetime.now()
    
    def get_memory(self, key: str) -> Any:
        """Get value from agent memory."""
        return self.memory.get(key)
    
    def communicate_with_agent(self, agent_name: str, message: Dict[str, Any]) -> Dict[str, Any]:
        """Communicate with another agent."""
        # This would be implemented by the coordinator
        return {"status": "communication_not_implemented"}


class TaskManagementAgent(BaseAgent):
    """Specialized agent for task management and prioritization."""
    
    def __init__(self, storage: StorageManager, ai_service: AIService):
        super().__init__(
            name="TaskManager",
            description="Manages tasks, priorities, and deadlines",
            storage=storage,
            ai_service=ai_service
        )
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process task-related requests."""
        if isinstance(input_data, str):
            return self._analyze_task_request(input_data, context)
        elif isinstance(input_data, Task):
            return self._analyze_task(input_data)
        else:
            return {"error": "Invalid input type"}
    
    def _analyze_task_request(self, request: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Analyze a task-related request."""
        tasks = self.storage.load_tasks()
        
        # Use AI to understand the request
        if self.ai_service:
            prompt = f"""
            Analyze this task management request: "{request}"
            
            Current tasks: {[t.title for t in tasks]}
            
            Determine:
            1. What action is being requested?
            2. What tasks are involved?
            3. What priority should be assigned?
            4. Any deadlines mentioned?
            
            Respond in JSON format with action, tasks, priority, and deadline.
            """
            
            try:
                response = self.ai_service.model.generate_content(prompt)
                analysis = self._parse_ai_response(response.text)
                return {
                    "agent": self.name,
                    "action": analysis.get("action", "unknown"),
                    "tasks": analysis.get("tasks", []),
                    "priority": analysis.get("priority", "medium"),
                    "deadline": analysis.get("deadline"),
                    "confidence": 0.8
                }
            except Exception as e:
                return {"error": f"AI analysis failed: {e}"}
        
        return {"error": "AI service not available"}
    
    def _analyze_task(self, task: Task) -> Dict[str, Any]:
        """Analyze a specific task."""
        analysis = {
            "agent": self.name,
            "task_id": task.id,
            "urgency_score": self._calculate_urgency(task),
            "complexity_score": self._estimate_complexity(task),
            "recommendations": []
        }
        
        # Add recommendations based on analysis
        if task.due_date and task.due_date < datetime.now():
            analysis["recommendations"].append("Task is overdue - consider reprioritizing")
        
        if task.priority == TaskPriority.HIGH and task.status == TaskStatus.NOT_STARTED:
            analysis["recommendations"].append("High priority task not started - consider immediate action")
        
        return analysis
    
    def _calculate_urgency(self, task: Task) -> float:
        """Calculate urgency score (0-1)."""
        if not task.due_date:
            return 0.3
        
        days_until_due = (task.due_date - datetime.now()).days
        
        if days_until_due < 0:
            return 1.0  # Overdue
        elif days_until_due == 0:
            return 0.9  # Due today
        elif days_until_due <= 1:
            return 0.8  # Due tomorrow
        elif days_until_due <= 3:
            return 0.6  # Due this week
        else:
            return 0.4  # Not urgent
    
    def _estimate_complexity(self, task: Task) -> float:
        """Estimate task complexity (0-1)."""
        complexity_indicators = [
            "review", "analyze", "research", "design", "implement", "create", "develop"
        ]
        
        text = (task.title + " " + (task.description or "")).lower()
        complexity_score = sum(1 for indicator in complexity_indicators if indicator in text)
        
        return min(complexity_score / 3.0, 1.0)
    
    def get_capabilities(self) -> List[str]:
        return [
            "task_analysis",
            "priority_suggestion",
            "deadline_management",
            "urgency_calculation",
            "complexity_estimation",
            "task_recommendations"
        ]
    
    def _parse_ai_response(self, response: str) -> Dict[str, Any]:
        """Parse AI response into structured data."""
        try:
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        return {}


class NotesAnalysisAgent(BaseAgent):
    """Specialized agent for analyzing and processing notes."""
    
    def __init__(self, storage: StorageManager, ai_service: AIService):
        super().__init__(
            name="NotesAnalyzer",
            description="Analyzes notes, extracts insights, and finds patterns",
            storage=storage,
            ai_service=ai_service
        )
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process note-related requests."""
        if isinstance(input_data, str):
            return self._analyze_note_content(input_data)
        elif isinstance(input_data, Note):
            return self._analyze_note(input_data)
        elif isinstance(input_data, List) and all(isinstance(n, Note) for n in input_data):
            return self._analyze_note_collection(input_data)
        else:
            return {"error": "Invalid input type"}
    
    def _analyze_note_content(self, content: str) -> Dict[str, Any]:
        """Analyze note content."""
        if not self.ai_service:
            return self._analyze_note_content_fallback(content)
        
        prompt = f"""
        Analyze this note content: "{content}"
        
        Extract:
        1. Key themes and topics
        2. Action items or tasks mentioned
        3. Important dates or deadlines
        4. People or entities mentioned
        5. Sentiment (positive, negative, neutral)
        6. Urgency level (low, medium, high)
        
        Respond in JSON format.
        """
        
        try:
            response = self.ai_service.model.generate_content(prompt)
            analysis = self._parse_ai_response(response.text)
            
            return {
                "agent": self.name,
                "themes": analysis.get("themes", []),
                "action_items": analysis.get("action_items", []),
                "dates": analysis.get("dates", []),
                "entities": analysis.get("entities", []),
                "sentiment": analysis.get("sentiment", "neutral"),
                "urgency": analysis.get("urgency", "medium"),
                "confidence": 0.8
            }
        except Exception as e:
            return {"error": f"Analysis failed: {e}"}
    
    def _analyze_note(self, note: Note) -> Dict[str, Any]:
        """Analyze a specific note."""
        return self._analyze_note_content(note.content)
    
    def _analyze_note_collection(self, notes: List[Note]) -> Dict[str, Any]:
        """Analyze a collection of notes for patterns."""
        if not self.ai_service:
            return self._analyze_note_collection_fallback(notes)
        
        # Combine all note content
        all_content = "\n\n".join([note.content for note in notes])
        
        prompt = f"""
        Analyze this collection of notes for patterns and insights:
        
        {all_content}
        
        Find:
        1. Common themes across notes
        2. Recurring topics or concerns
        3. Timeline patterns
        4. Important trends
        5. Action items that appear multiple times
        
        Respond in JSON format.
        """
        
        try:
            response = self.ai_service.model.generate_content(prompt)
            analysis = self._parse_ai_response(response.text)
            
            return {
                "agent": self.name,
                "common_themes": analysis.get("common_themes", []),
                "recurring_topics": analysis.get("recurring_topics", []),
                "timeline_patterns": analysis.get("timeline_patterns", []),
                "trends": analysis.get("trends", []),
                "repeated_actions": analysis.get("repeated_actions", []),
                "total_notes_analyzed": len(notes)
            }
        except Exception as e:
            return {"error": f"Collection analysis failed: {e}"}
    
    def get_capabilities(self) -> List[str]:
        return [
            "note_analysis",
            "theme_extraction",
            "action_item_detection",
            "sentiment_analysis",
            "pattern_recognition",
            "collection_analysis"
        ]
    
    def _parse_ai_response(self, response: str) -> Dict[str, Any]:
        """Parse AI response into structured data."""
        try:
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        return {}
    
    def _analyze_note_content_fallback(self, content: str) -> Dict[str, Any]:
        """Fallback note content analysis without AI."""
        # Simple keyword-based analysis
        themes = []
        action_items = []
        sentiment = "neutral"
        urgency = "medium"
        
        content_lower = content.lower()
        
        # Extract themes based on keywords
        if any(word in content_lower for word in ["meeting", "discuss", "talk"]):
            themes.append("meeting")
        if any(word in content_lower for word in ["project", "development", "work"]):
            themes.append("project")
        if any(word in content_lower for word in ["client", "customer", "user"]):
            themes.append("client")
        if any(word in content_lower for word in ["deadline", "due", "urgent"]):
            themes.append("deadline")
            urgency = "high"
        if any(word in content_lower for word in ["positive", "good", "great", "excellent"]):
            sentiment = "positive"
        elif any(word in content_lower for word in ["negative", "bad", "problem", "issue"]):
            sentiment = "negative"
        
        # Extract action items
        if "action items:" in content_lower:
            # Simple extraction of numbered items
            import re
            action_matches = re.findall(r'\d+\)\s*([^.\n]+)', content)
            action_items.extend(action_matches)
        
        return {
            "agent": self.name,
            "themes": themes,
            "action_items": action_items,
            "dates": [],
            "entities": [],
            "sentiment": sentiment,
            "urgency": urgency,
            "confidence": 0.6
        }
    
    def _analyze_note_collection_fallback(self, notes: List[Note]) -> Dict[str, Any]:
        """Fallback note collection analysis without AI."""
        # Simple pattern analysis
        all_content = " ".join([note.content for note in notes]).lower()
        
        common_themes = []
        recurring_topics = []
        
        # Find common themes
        theme_keywords = {
            "meeting": ["meeting", "discuss", "talk", "conference"],
            "project": ["project", "development", "work", "task"],
            "client": ["client", "customer", "user", "stakeholder"],
            "deadline": ["deadline", "due", "urgent", "timeline"],
            "feedback": ["feedback", "review", "comment", "suggestion"]
        }
        
        for theme, keywords in theme_keywords.items():
            count = sum(1 for keyword in keywords if keyword in all_content)
            if count >= 2:  # Appears in multiple notes
                common_themes.append(theme)
                recurring_topics.append(f"{theme} mentioned {count} times")
        
        return {
            "agent": self.name,
            "common_themes": common_themes,
            "recurring_topics": recurring_topics,
            "timeline_patterns": [],
            "trends": [f"Found {len(common_themes)} common themes across notes"],
            "repeated_actions": [],
            "total_notes_analyzed": len(notes)
        }


class SchedulingAgent(BaseAgent):
    """Specialized agent for scheduling and time management."""
    
    def __init__(self, storage: StorageManager, ai_service: AIService):
        super().__init__(
            name="Scheduler",
            description="Manages schedules, deadlines, and time allocation",
            storage=storage,
            ai_service=ai_service
        )
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process scheduling requests."""
        if isinstance(input_data, str):
            return self._analyze_scheduling_request(input_data)
        elif isinstance(input_data, List) and all(isinstance(t, Task) for t in input_data):
            return self._create_schedule(input_data)
        else:
            return {"error": "Invalid input type"}
    
    def _analyze_scheduling_request(self, request: str) -> Dict[str, Any]:
        """Analyze a scheduling request."""
        tasks = self.storage.load_tasks()
        
        if not self.ai_service:
            return {"error": "AI service not available"}
        
        prompt = f"""
        Analyze this scheduling request: "{request}"
        
        Current tasks with deadlines:
        {[(t.title, t.due_date.strftime('%Y-%m-%d') if t.due_date else 'No deadline') for t in tasks]}
        
        Determine:
        1. What scheduling action is needed?
        2. Which tasks are involved?
        3. What time constraints exist?
        4. What is the optimal schedule?
        
        Respond in JSON format.
        """
        
        try:
            response = self.ai_service.model.generate_content(prompt)
            analysis = self._parse_ai_response(response.text)
            
            return {
                "agent": self.name,
                "action": analysis.get("action", "unknown"),
                "involved_tasks": analysis.get("involved_tasks", []),
                "time_constraints": analysis.get("time_constraints", []),
                "optimal_schedule": analysis.get("optimal_schedule", []),
                "confidence": 0.8
            }
        except Exception as e:
            return {"error": f"Scheduling analysis failed: {e}"}
    
    def _create_schedule(self, tasks: List[Task]) -> Dict[str, Any]:
        """Create an optimal schedule for tasks."""
        # Sort tasks by priority and deadline
        sorted_tasks = sorted(tasks, key=lambda t: (
            t.priority == TaskPriority.HIGH,
            t.due_date or datetime.max,
            t.created_at
        ), reverse=True)
        
        schedule = []
        current_time = datetime.now()
        
        for task in sorted_tasks:
            # Estimate task duration (simplified)
            estimated_duration = self._estimate_task_duration(task)
            
            schedule_item = {
                "task_id": task.id,
                "task_title": task.title,
                "priority": task.priority.value,
                "due_date": task.due_date.isoformat() if task.due_date else None,
                "estimated_duration_hours": estimated_duration,
                "suggested_start": current_time.isoformat(),
                "urgency_score": self._calculate_urgency(task)
            }
            
            schedule.append(schedule_item)
            current_time += timedelta(hours=estimated_duration)
        
        return {
            "agent": self.name,
            "schedule": schedule,
            "total_estimated_hours": sum(item["estimated_duration_hours"] for item in schedule),
            "tasks_scheduled": len(schedule)
        }
    
    def _estimate_task_duration(self, task: Task) -> float:
        """Estimate task duration in hours."""
        # Simple heuristic based on task complexity and priority
        base_duration = 2.0  # 2 hours base
        
        if task.priority == TaskPriority.HIGH:
            base_duration *= 1.5
        elif task.priority == TaskPriority.LOW:
            base_duration *= 0.7
        
        # Adjust based on task description
        description = (task.title + " " + (task.description or "")).lower()
        
        if any(word in description for word in ["review", "check", "quick"]):
            base_duration *= 0.5
        elif any(word in description for word in ["create", "develop", "implement", "build"]):
            base_duration *= 2.0
        elif any(word in description for word in ["research", "analyze", "study"]):
            base_duration *= 1.5
        
        return max(0.5, min(base_duration, 8.0))  # Between 30 minutes and 8 hours
    
    def _calculate_urgency(self, task: Task) -> float:
        """Calculate urgency score (0-1)."""
        if not task.due_date:
            return 0.3
        
        days_until_due = (task.due_date - datetime.now()).days
        
        if days_until_due < 0:
            return 1.0  # Overdue
        elif days_until_due == 0:
            return 0.9  # Due today
        elif days_until_due <= 1:
            return 0.8  # Due tomorrow
        elif days_until_due <= 3:
            return 0.6  # Due this week
        else:
            return 0.4  # Not urgent
    
    def get_capabilities(self) -> List[str]:
        return [
            "schedule_creation",
            "deadline_analysis",
            "time_estimation",
            "priority_scheduling",
            "workload_balancing",
            "urgency_calculation"
        ]
    
    def _parse_ai_response(self, response: str) -> Dict[str, Any]:
        """Parse AI response into structured data."""
        try:
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        return {}


class InsightsAgent(BaseAgent):
    """Specialized agent for generating insights and recommendations."""
    
    def __init__(self, storage: StorageManager, ai_service: AIService):
        super().__init__(
            name="InsightsGenerator",
            description="Generates insights, recommendations, and strategic advice",
            storage=storage,
            ai_service=ai_service
        )
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process insight requests."""
        if isinstance(input_data, str):
            return self._generate_insights(input_data, context)
        else:
            return self._generate_general_insights()
    
    def _generate_insights(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Generate insights based on a specific query."""
        tasks = self.storage.load_tasks()
        notes = self.storage.load_notes()
        
        if not self.ai_service:
            return {"error": "AI service not available"}
        
        prompt = f"""
        Based on the user's query: "{query}"
        
        Current tasks: {[(t.title, t.status.value, t.priority.value) for t in tasks]}
        Recent notes: {[n.content[:100] + "..." for n in notes[-5:]]}
        
        Provide insights and recommendations in JSON format:
        1. Key insights about the current situation
        2. Specific recommendations
        3. Potential risks or concerns
        4. Opportunities to consider
        5. Next steps to take
        """
        
        try:
            response = self.ai_service.model.generate_content(prompt)
            analysis = self._parse_ai_response(response.text)
            
            return {
                "agent": self.name,
                "query": query,
                "insights": analysis.get("insights", []),
                "recommendations": analysis.get("recommendations", []),
                "risks": analysis.get("risks", []),
                "opportunities": analysis.get("opportunities", []),
                "next_steps": analysis.get("next_steps", []),
                "confidence": 0.8
            }
        except Exception as e:
            return {"error": f"Insight generation failed: {e}"}
    
    def _generate_general_insights(self) -> Dict[str, Any]:
        """Generate general insights about the user's productivity."""
        tasks = self.storage.load_tasks()
        notes = self.storage.load_notes()
        
        # Calculate basic statistics
        total_tasks = len(tasks)
        completed_tasks = len([t for t in tasks if t.status == TaskStatus.COMPLETED])
        overdue_tasks = len([t for t in tasks if t.due_date and t.due_date < datetime.now() and t.status != TaskStatus.COMPLETED])
        high_priority_tasks = len([t for t in tasks if t.priority == TaskPriority.HIGH])
        
        insights = []
        recommendations = []
        
        # Generate insights based on statistics
        if completed_tasks > 0:
            completion_rate = completed_tasks / total_tasks
            insights.append(f"Task completion rate: {completion_rate:.1%}")
            
            if completion_rate > 0.8:
                insights.append("Excellent task completion rate!")
            elif completion_rate < 0.5:
                recommendations.append("Consider breaking down large tasks into smaller, manageable pieces")
        
        if overdue_tasks > 0:
            insights.append(f"{overdue_tasks} overdue tasks need attention")
            recommendations.append("Review and reprioritize overdue tasks")
        
        if high_priority_tasks > 3:
            insights.append("Many high-priority tasks - consider delegating or rescheduling some")
            recommendations.append("Focus on the most critical high-priority tasks first")
        
        if len(notes) > 0:
            insights.append(f"Active note-taking with {len(notes)} notes recorded")
        
        return {
            "agent": self.name,
            "insights": insights,
            "recommendations": recommendations,
            "statistics": {
                "total_tasks": total_tasks,
                "completed_tasks": completed_tasks,
                "overdue_tasks": overdue_tasks,
                "high_priority_tasks": high_priority_tasks,
                "total_notes": len(notes)
            }
        }
    
    def get_capabilities(self) -> List[str]:
        return [
            "insight_generation",
            "recommendation_engine",
            "productivity_analysis",
            "risk_assessment",
            "opportunity_identification",
            "strategic_advice"
        ]
    
    def _parse_ai_response(self, response: str) -> Dict[str, Any]:
        """Parse AI response into structured data."""
        try:
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        return {}


class AgentCoordinator:
    """Coordinates communication between multiple agents."""
    
    def __init__(self, storage: StorageManager, ai_service: AIService = None):
        self.storage = storage
        self.ai_service = ai_service
        self.agents = {}
        self.communication_log = []
        
        # Initialize agents
        self._initialize_agents()
    
    def _initialize_agents(self):
        """Initialize all agents."""
        self.agents = {
            "task_manager": TaskManagementAgent(self.storage, self.ai_service),
            "notes_analyzer": NotesAnalysisAgent(self.storage, self.ai_service),
            "scheduler": SchedulingAgent(self.storage, self.ai_service),
            "insights_generator": InsightsAgent(self.storage, self.ai_service)
        }
    
    def process_request(self, request: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process a request by routing it to appropriate agents."""
        if not context:
            context = {}
        
        # Determine which agents should handle this request
        relevant_agents = self._determine_relevant_agents(request)
        
        results = {}
        
        for agent_name in relevant_agents:
            agent = self.agents[agent_name]
            try:
                result = agent.process(request, context)
                results[agent_name] = result
                
                # Log communication
                self.communication_log.append({
                    "timestamp": datetime.now(),
                    "request": request,
                    "agent": agent_name,
                    "result": result
                })
                
            except Exception as e:
                results[agent_name] = {"error": f"Agent {agent_name} failed: {e}"}
        
        # Combine results from multiple agents
        combined_result = self._combine_results(results, request)
        
        return combined_result
    
    def _determine_relevant_agents(self, request: str) -> List[str]:
        """Determine which agents should handle a request."""
        request_lower = request.lower()
        relevant_agents = []
        
        # Task-related keywords
        task_keywords = ["task", "todo", "deadline", "priority", "complete", "finish"]
        if any(keyword in request_lower for keyword in task_keywords):
            relevant_agents.append("task_manager")
            relevant_agents.append("scheduler")
        
        # Note-related keywords
        note_keywords = ["note", "meeting", "summary", "analyze", "insight"]
        if any(keyword in request_lower for keyword in note_keywords):
            relevant_agents.append("notes_analyzer")
        
        # Scheduling keywords
        schedule_keywords = ["schedule", "time", "when", "plan", "calendar"]
        if any(keyword in request_lower for keyword in schedule_keywords):
            relevant_agents.append("scheduler")
        
        # Insight keywords
        insight_keywords = ["insight", "recommend", "suggest", "advice", "what should"]
        if any(keyword in request_lower for keyword in insight_keywords):
            relevant_agents.append("insights_generator")
        
        # If no specific agents identified, use all agents
        if not relevant_agents:
            relevant_agents = list(self.agents.keys())
        
        return relevant_agents
    
    def _combine_results(self, results: Dict[str, Any], original_request: str) -> Dict[str, Any]:
        """Combine results from multiple agents."""
        combined = {
            "original_request": original_request,
            "timestamp": datetime.now().isoformat(),
            "agents_consulted": list(results.keys()),
            "results": results,
            "summary": self._generate_summary(results, original_request)
        }
        
        return combined
    
    def _generate_summary(self, results: Dict[str, Any], original_request: str) -> str:
        """Generate a summary of all agent results."""
        if not self.ai_service:
            return "Multiple agents processed your request. Check individual results for details."
        
        # Create a summary of all results
        results_summary = []
        for agent_name, result in results.items():
            if "error" not in result:
                results_summary.append(f"{agent_name}: {str(result)[:100]}...")
        
        prompt = f"""
        Original request: "{original_request}"
        
        Agent results summary:
        {chr(10).join(results_summary)}
        
        Provide a concise, helpful summary of what the agents found and recommend.
        """
        
        try:
            response = self.ai_service.model.generate_content(prompt)
            return response.text
        except:
            return "Multiple agents processed your request. Check individual results for details."
    
    def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents."""
        status = {}
        for name, agent in self.agents.items():
            status[name] = {
                "name": agent.name,
                "description": agent.description,
                "capabilities": agent.get_capabilities(),
                "last_activity": agent.last_activity.isoformat(),
                "memory_size": len(agent.memory)
            }
        return status
    
    def get_communication_log(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent communication log entries."""
        return self.communication_log[-limit:]
