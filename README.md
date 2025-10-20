# AI Personal Assistant Agent - Multi-Agent System

An intelligent CLI-based personal assistant with **multiple specialized AI agents** that work together to help manage tasks and notes with advanced AI-powered features.

## 🤖 Multi-Agent Architecture

The system features **4 specialized AI agents** plus a coordinator:

- **Task Management Agent**: Analyzes tasks, calculates urgency/complexity, suggests priorities
- **Notes Analysis Agent**: Extracts themes, detects action items, analyzes sentiment and patterns
- **Scheduling Agent**: Creates optimal schedules, estimates time, balances workload
- **Insights Agent**: Generates productivity insights, recommendations, and strategic advice
- **Agent Coordinator**: Routes requests, combines results, manages inter-agent communication

### System Architecture Diagram

```mermaid
graph TB
    subgraph "User Interface Layer"
        CLI[CLI Interface]
        CMD[Commands]
    end
    
    subgraph "Multi-Agent System"
        COORD[Agent Coordinator]
        
        subgraph "Specialized Agents"
            TASK[Task Management Agent]
            NOTES[Notes Analysis Agent]
            SCHED[Scheduling Agent]
            INSIGHT[Insights Agent]
        end
    end
    
    subgraph "AI Services"
        AI[Gemini AI Service]
        FALLBACK[Fallback Methods]
    end
    
    subgraph "Data Layer"
        STORAGE[Storage Manager]
        TASKS[(Tasks)]
        NOTES_DATA[(Notes)]
        MEMORY[(Memory)]
    end
    
    CLI --> CMD
    CMD --> COORD
    COORD --> TASK
    COORD --> NOTES
    COORD --> SCHED
    COORD --> INSIGHT
    
    TASK --> AI
    NOTES --> AI
    SCHED --> AI
    INSIGHT --> AI
    
    TASK --> FALLBACK
    NOTES --> FALLBACK
    SCHED --> FALLBACK
    INSIGHT --> FALLBACK
    
    TASK --> STORAGE
    NOTES --> STORAGE
    SCHED --> STORAGE
    INSIGHT --> STORAGE
    
    STORAGE --> TASKS
    STORAGE --> NOTES_DATA
    STORAGE --> MEMORY
    
    COORD -.-> TASK
    COORD -.-> NOTES
    COORD -.-> SCHED
    COORD -.-> INSIGHT
```

### Agent Interaction Flow

```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Coordinator
    participant TaskAgent
    participant NotesAgent
    participant SchedulerAgent
    participant InsightsAgent
    participant AI
    participant Storage
    
    User->>CLI: Command: "What should I focus on today?"
    CLI->>Coordinator: Process request
    Coordinator->>Coordinator: Determine relevant agents
    
    par Task Analysis
        Coordinator->>TaskAgent: Analyze tasks
        TaskAgent->>Storage: Load tasks
        Storage-->>TaskAgent: Return tasks
        TaskAgent->>AI: Analyze task priorities
        AI-->>TaskAgent: Return analysis
        TaskAgent-->>Coordinator: Task insights
    and Notes Analysis
        Coordinator->>NotesAgent: Analyze notes
        NotesAgent->>Storage: Load notes
        Storage-->>NotesAgent: Return notes
        NotesAgent->>AI: Extract patterns
        AI-->>NotesAgent: Return patterns
        NotesAgent-->>Coordinator: Note insights
    and Scheduling
        Coordinator->>SchedulerAgent: Generate schedule
        SchedulerAgent->>Storage: Load tasks
        Storage-->>SchedulerAgent: Return tasks
        SchedulerAgent->>SchedulerAgent: Calculate optimal schedule
        SchedulerAgent-->>Coordinator: Schedule recommendations
    and Insights Generation
        Coordinator->>InsightsAgent: Generate insights
        InsightsAgent->>Storage: Load data
        Storage-->>InsightsAgent: Return data
        InsightsAgent->>AI: Generate recommendations
        AI-->>InsightsAgent: Return insights
        InsightsAgent-->>Coordinator: Strategic advice
    end
    
    Coordinator->>Coordinator: Combine results
    Coordinator-->>CLI: Combined response
    CLI-->>User: Display results
```

## Features

- **Multi-Agent Intelligence**: Multiple specialized AI agents collaborate on requests
- **Task Management**: Add, update, delete, and list tasks with AI analysis
- **Notes Management**: Store and analyze notes with pattern recognition
- **AI Scheduling**: Generate optimal schedules with time estimation
- **Intelligent Insights**: Get AI-powered recommendations and productivity analysis
- **CLI Interface**: Natural language commands with rich terminal output
- **Context Awareness**: Agents maintain memory and share context

### Data Flow Architecture

```mermaid
flowchart TD
    subgraph "Input Sources"
        USER[User Commands]
        CLI_CMD[CLI Commands]
        API[API Requests]
    end
    
    subgraph "Processing Layer"
        PARSER[Command Parser]
        ROUTER[Request Router]
        
        subgraph "Agent Processing"
            TASK_PROC[Task Processing]
            NOTE_PROC[Note Processing]
            SCHED_PROC[Schedule Processing]
            INSIGHT_PROC[Insight Processing]
        end
    end
    
    subgraph "AI Processing"
        AI_SERVICE[AI Service]
        FALLBACK_LOGIC[Fallback Logic]
        ANALYSIS[Content Analysis]
    end
    
    subgraph "Data Management"
        STORAGE_MGR[Storage Manager]
        VALIDATION[Data Validation]
        PERSISTENCE[Data Persistence]
    end
    
    subgraph "Output Generation"
        FORMATTER[Response Formatter]
        RICH_OUTPUT[Rich Terminal Output]
        JSON_OUT[JSON Output]
    end
    
    USER --> CLI_CMD
    CLI_CMD --> PARSER
    API --> PARSER
    
    PARSER --> ROUTER
    ROUTER --> TASK_PROC
    ROUTER --> NOTE_PROC
    ROUTER --> SCHED_PROC
    ROUTER --> INSIGHT_PROC
    
    TASK_PROC --> AI_SERVICE
    NOTE_PROC --> AI_SERVICE
    SCHED_PROC --> AI_SERVICE
    INSIGHT_PROC --> AI_SERVICE
    
    AI_SERVICE --> ANALYSIS
    AI_SERVICE --> FALLBACK_LOGIC
    
    TASK_PROC --> STORAGE_MGR
    NOTE_PROC --> STORAGE_MGR
    SCHED_PROC --> STORAGE_MGR
    INSIGHT_PROC --> STORAGE_MGR
    
    STORAGE_MGR --> VALIDATION
    VALIDATION --> PERSISTENCE
    
    TASK_PROC --> FORMATTER
    NOTE_PROC --> FORMATTER
    SCHED_PROC --> FORMATTER
    INSIGHT_PROC --> FORMATTER
    
    FORMATTER --> RICH_OUTPUT
    FORMATTER --> JSON_OUT
```

## Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Set up your Gemini API key (optional but recommended):**
```bash
# The system comes pre-configured with a Gemini API key
# Model: gemini-2.0-flash
# To use your own API key, edit config.py and replace the GEMINI_API_KEY value
```
Get your API key from: https://makersuite.google.com/app/apikey

3. **Test the API connection:**
```bash
# Test the Gemini API connection
python setup_api.py
```

4. **Run the multi-agent assistant:**
```bash
# Multi-agent system (recommended)
python multi_agent_assistant.py --help

# Show all available agents
python multi_agent_assistant.py agents

# Or use the single-agent versions
python assistant_simple.py --help  # Windows-compatible
python assistant.py --help         # Full-featured
```

## Usage Examples

### Multi-Agent System
```bash
# Show all available agents
python multi_agent_assistant.py agents

# Ask multiple agents a question
python multi_agent_assistant.py ask "What should I focus on today?"

# Ask specific agents only
python multi_agent_assistant.py ask "Schedule my tasks" --agents "scheduler,task_manager"
```

### Task Management with AI Analysis
```bash
# Add a task with multi-agent analysis
python multi_agent_assistant.py add-task "Finish quarterly report" --priority high --due 2025-01-15

# List tasks with AI analysis
python multi_agent_assistant.py list-tasks --analyze

# Get AI-generated schedule
python multi_agent_assistant.py schedule

# Update a task
python multi_agent_assistant.py update-task <task_id> --status completed
```

### Notes Management with Pattern Recognition
```bash
# Add a note with multi-agent analysis
python multi_agent_assistant.py add-note "Team meeting discussed design sprint for next week"

# Analyze all notes for patterns
python multi_agent_assistant.py analyze-notes

# Get AI insights and recommendations
python multi_agent_assistant.py insights
```

### Agent Communication
```bash
# Show agent communication log
python multi_agent_assistant.py agent-log

# Get productivity insights
python multi_agent_assistant.py insights
```

## Available Commands

### Command Processing Flow

```mermaid
flowchart LR
    subgraph "Command Categories"
        MULTI[Multi-Agent Commands]
        TASK[Task Commands]
        NOTE[Note Commands]
    end
    
    subgraph "Multi-Agent Commands"
        AGENTS[agents]
        ASK[ask]
        ASK_SPECIFIC[ask --agents]
        LOG[agent-log]
    end
    
    subgraph "Task Commands"
        ADD_TASK[add-task]
        LIST_TASKS[list-tasks]
        SCHEDULE[schedule]
        UPDATE_TASK[update-task]
        DELETE_TASK[delete-task]
    end
    
    subgraph "Note Commands"
        ADD_NOTE[add-note]
        ANALYZE_NOTES[analyze-notes]
        INSIGHTS[insights]
    end
    
    subgraph "Agent Routing"
        COORD[Coordinator]
        TASK_AGENT[Task Agent]
        NOTE_AGENT[Note Agent]
        SCHED_AGENT[Scheduler Agent]
        INSIGHT_AGENT[Insights Agent]
    end
    
    MULTI --> AGENTS
    MULTI --> ASK
    MULTI --> ASK_SPECIFIC
    MULTI --> LOG
    
    TASK --> ADD_TASK
    TASK --> LIST_TASKS
    TASK --> SCHEDULE
    TASK --> UPDATE_TASK
    TASK --> DELETE_TASK
    
    NOTE --> ADD_NOTE
    NOTE --> ANALYZE_NOTES
    NOTE --> INSIGHTS
    
    AGENTS --> COORD
    ASK --> COORD
    ASK_SPECIFIC --> COORD
    LOG --> COORD
    
    ADD_TASK --> TASK_AGENT
    LIST_TASKS --> TASK_AGENT
    SCHEDULE --> SCHED_AGENT
    UPDATE_TASK --> TASK_AGENT
    DELETE_TASK --> TASK_AGENT
    
    ADD_NOTE --> NOTE_AGENT
    ANALYZE_NOTES --> NOTE_AGENT
    INSIGHTS --> INSIGHT_AGENT
    
    COORD --> TASK_AGENT
    COORD --> NOTE_AGENT
    COORD --> SCHED_AGENT
    COORD --> INSIGHT_AGENT
```

### Multi-Agent System Commands

#### `agents` - Show all available agents
**Command:** `python multi_agent_assistant.py agents`

**Expected Output:**
```
AI service initialized successfully
Multi-Agent System Status
==================================================
+---------------------------- Agent: Task_Manager -----------------------------+
| Name: TaskManager                                                            |
| Description: Manages tasks, priorities, and deadlines                        |
| Capabilities: task_analysis, priority_suggestion, deadline_management,       |
| urgency_calculation, complexity_estimation, task_recommendations             |
| Last Activity: 2025-10-11T11:28:58.340245                                    |
| Memory Items: 0                                                              |
+------------------------------------------------------------------------------+

+--------------------------- Agent: Notes_Analyzer ----------------------------+
| Name: NotesAnalyzer                                                          |
| Description: Analyzes notes, extracts insights, and finds patterns           |
| Capabilities: note_analysis, theme_extraction, action_item_detection,        |
| sentiment_analysis, pattern_recognition, collection_analysis                 |
| Last Activity: 2025-10-11T11:28:58.340266                                    |
| Memory Items: 0                                                              |
+------------------------------------------------------------------------------+

+------------------------------ Agent: Scheduler ------------------------------+
| Name: Scheduler                                                              |
| Description: Manages schedules, deadlines, and time allocation               |
| Capabilities: schedule_creation, deadline_analysis, time_estimation,         |
| priority_scheduling, workload_balancing, urgency_calculation                 |
| Last Activity: 2025-10-11T11:28:58.340269                                    |
| Memory Items: 0                                                              |
+------------------------------------------------------------------------------+

+------------------------- Agent: Insights_Generator --------------------------+
| Name: InsightsGenerator                                                      |
| Description: Generates insights, recommendations, and strategic advice       |
| Capabilities: insight_generation, recommendation_engine,                     |
| productivity_analysis, risk_assessment, opportunity_identification,          |
| strategic_advice                                                             |
| Last Activity: 2025-10-11T11:28:58.340271                                    |
| Memory Items: 0                                                              |
+------------------------------------------------------------------------------+
```

#### `ask` - Ask multiple agents a question
**Command:** `python multi_agent_assistant.py ask "What should I focus on today?"`

**Expected Output:**
```
AI service initialized successfully
Processing question with multiple agents: What should I focus on today?

Multi-Agent Analysis Results
==================================================
+--------------------------- Combined Agent Summary ---------------------------+
| Based on the InsightsGenerator agent, it seems there are multiple            |
| entries/insights available. To give you a helpful recommendation on what to  |
| focus on, I need to see the actual insights generated. Could you please      |
| provide the full list of insights from the agent? Then I can summarize and   |
| recommend what to prioritize.                                                |
+------------------------------------------------------------------------------+

Individual Agent Results:
+-------------------------- Insights Generator Agent --------------------------+
| {'agent': 'InsightsGenerator', 'query': 'What should I focus on today?',     |
| 'insights': ["Multiple entries for 'Complete quarterly report' suggest       |
| duplication or a task broken down into smaller parts with similar            |
| descriptions, indicating a potential need for better task management and     |
| clarification. The 'Finish quarterly report' task reinforces this point.",   |
| "Several tasks are marked as 'high' priority and 'not_started', indicating a |
| significant workload and a potential for feeling overwhelmed.", '...         |
+------------------------------------------------------------------------------+
```

#### `ask --agents` - Ask specific agents only
**Command:** `python multi_agent_assistant.py ask "Schedule my tasks" --agents "scheduler,task_manager"`

**Expected Output:**
```
AI service initialized successfully
Processing question with multiple agents: Schedule my tasks

Multi-Agent Analysis Results
==================================================
+--------------------------- Combined Agent Summary ---------------------------+
| The Scheduler and Task Manager agents have analyzed your request to schedule |
| tasks. Based on their analysis, here are the key recommendations:           |
|                                                                              |
| 1. **Priority-based scheduling**: Focus on high-priority tasks first        |
| 2. **Time estimation**: Allocate appropriate time based on task complexity   |
| 3. **Deadline awareness**: Consider due dates when scheduling               |
| 4. **Workload balancing**: Distribute tasks evenly across available time    |
+------------------------------------------------------------------------------+

Individual Agent Results:
+------------------------------ Scheduler Agent -------------------------------+
| {'agent': 'Scheduler', 'action': 'schedule_creation', 'involved_tasks':      |
| ['Complete quarterly report', 'Project documentation'], 'time_constraints':  |
| ['High priority tasks due soon'], 'optimal_schedule': ['Morning: High        |
| priority tasks', 'Afternoon: Medium priority tasks']}                        |
+------------------------------------------------------------------------------+

+---------------------------- Task Manager Agent ------------------------------+
| {'agent': 'TaskManager', 'urgency_scores': {'Complete quarterly report':     |
| 0.9, 'Project documentation': 0.8}, 'recommendations': ['Start with highest |
| urgency tasks', 'Break down complex tasks into smaller parts']}              |
+------------------------------------------------------------------------------+
```

#### `agent-log` - Show agent communication log
**Command:** `python multi_agent_assistant.py agent-log`

**Expected Output:**
```
AI service initialized successfully
Recent Agent Communication Log (Last 10 entries)
============================================================
+---------------------------- Log Entry - 2025-10-11 11:30:15 ----------------+
| Request: What should I focus on today?                                      |
| Agent: insights_generator                                                    |
| Result: {'agent': 'InsightsGenerator', 'insights': ['Focus on high-priority |
| tasks', 'Complete overdue items first'], 'recommendations': ['Prioritize    |
| quarterly report', 'Schedule follow-up meetings']}                          |
+------------------------------------------------------------------------------+

+---------------------------- Log Entry - 2025-10-11 11:25:42 ----------------+
| Request: Schedule my tasks                                                   |
| Agent: scheduler                                                             |
| Result: {'agent': 'Scheduler', 'schedule': [{'task': 'Complete report',     |
| 'time': '09:00-11:00', 'priority': 'high'}], 'total_hours': 8.5}           |
+------------------------------------------------------------------------------+
```

### Task Management Commands

#### `add-task` - Add task with AI analysis
**Command:** `python multi_agent_assistant.py add-task "Complete quarterly report" --priority high --due 2025-01-15`

**Expected Output:**
```
AI service initialized successfully
Analyzing task with AI agents...
Task added successfully!
ID: cf727bcf-766f-49c7-bb2b-d8077662a7d7
Title: Complete quarterly report
Priority: High
Due: 2025-01-15 (OVERDUE)
Urgency Score: 1.00
Agent Recommendations:
  • Task is overdue - consider reprioritizing
  • High priority task not started - consider immediate action
```

#### `list-tasks` - List tasks with optional AI analysis
**Command:** `python multi_agent_assistant.py list-tasks --analyze`

**Expected Output:**
```
AI service initialized successfully
                                     Tasks                                      
+------------------------------------------------------------------------------+
| ID      || Status         | Priority    | Due Date             | Created     |
|---------++----------------+-------------+----------------------+-------------|
| cf727b || Not_Started    | High        | 2025-01-15 (OVERDUE) | 2025-10-11  |
| c65818 || Not_Started    | High        | 2025-01-20 (OVERDUE) | 2025-10-11  |
| 5bc73f || Not_Started    | High        | 2025-01-15 (OVERDUE) | 2025-10-11  |
| b363a8 || Not_Started    | High        | 2025-01-15 (OVERDUE) | 2025-10-11  |
| fecfb5 || Not_Started    | Medium      | 2025-01-25 (OVERDUE) | 2025-10-11  |
+------------------------------------------------------------------------------+
Total: 5 | Completed: 0 | In Progress: 0 | Overdue: 5
```

#### `schedule` - Get AI-generated schedule
**Command:** `python multi_agent_assistant.py schedule`

**Expected Output:**
```
AI service initialized successfully
Generating optimal schedule with AI agents...
AI-Generated Schedule
==================================================
                                  Recommended Schedule                          
+-------------------------------------------------------------------------------+
| Task                      | Priority   | Due Date        | Est. Hours   | Urge|
|---------------------------+------------+-----------------+--------------+-----|
| Complete quarterly report | High       | 2025-01-15      | 3.0h         | 1.00|
| Complete project          | High       | 2025-01-20      | 3.0h         | 1.00|
| documentation             |            |                 |              |     |
| Test task 1               | High       | 2025-01-20      | 3.0h         | 1.00|
| Test task 2               | Medium     | 2025-01-25      | 2.0h         | 1.00|
+-------------------------------------------------------------------------------+

Total estimated time: 11.0 hours
Tasks scheduled: 4
```

#### `update-task` - Update an existing task
**Command:** `python multi_agent_assistant.py update-task cf727bcf-766f-49c7-bb2b-d8077662a7d7 --status completed`

**Expected Output:**
```
AI service initialized successfully
Task updated successfully!
Complete quarterly report - Completed - High
```

#### `delete-task` - Delete a task
**Command:** `python multi_agent_assistant.py delete-task cf727bcf-766f-49c7-bb2b-d8077662a7d7`

**Expected Output:**
```
AI service initialized successfully
Task cf727bcf-766f-49c7-bb2b-d8077662a7d7 deleted successfully!
```

### Notes Management Commands

#### `add-note` - Add note with multi-agent analysis
**Command:** `python multi_agent_assistant.py add-note "Team meeting discussed the new project timeline. We need to accelerate development by 2 weeks. Action items: 1) Review sprint capacity 2) Identify bottlenecks 3) Schedule follow-up meeting"`

**Expected Output:**
```
AI service initialized successfully
Analyzing note with AI agents...
Note added successfully!
ID: f0326f21-67fd-4698-befa-4ea84d667cbf
Themes: meeting, project, deadline
Action Items Detected:
  • Review sprint capacity 2) Identify bottlenecks 3) Schedule follow-up meeting
Sentiment: neutral
Urgency Level: medium
```

#### `analyze-notes` - Analyze all notes for patterns
**Command:** `python multi_agent_assistant.py analyze-notes`

**Expected Output:**
```
AI service initialized successfully
Analyzing 5 notes with AI agents...
Notes Analysis Results
==================================================
+------------------------------- Common Themes --------------------------------+
| • meeting                                                                    |
| • project                                                                    |
| • feedback                                                                   |
+------------------------------------------------------------------------------+

+------------------------------ Recurring Topics ------------------------------+
| • meeting mentioned 2 times                                                  |
| • project mentioned 2 times                                                  |
| • feedback mentioned 2 times                                                 |
+------------------------------------------------------------------------------+

+----------------------------- Identified Trends ------------------------------+
| • Found 3 common themes across notes                                         |
+------------------------------------------------------------------------------+

Analysis completed for 5 notes
```

#### `insights` - Get AI insights and recommendations
**Command:** `python multi_agent_assistant.py insights`

**Expected Output:**
```
AI service initialized successfully
Generating insights with AI agents...
AI-Generated Insights
==================================================
+-------------------------------- Key Insights --------------------------------+|
| • Task completion rate: 16.7%                                                |
| • 5 overdue tasks need attention                                             |
| • Many high-priority tasks - consider delegating or rescheduling some        |
| • Active note-taking with 4 notes recorded                                   |
+------------------------------------------------------------------------------+

+------------------------------ Recommendations -------------------------------+
| • Consider breaking down large tasks into smaller, manageable pieces         |
| • Review and reprioritize overdue tasks                                      |
| • Focus on the most critical high-priority tasks first                       |
+------------------------------------------------------------------------------+

+----------------------------- Current Statistics -----------------------------+
| Total Tasks: 6                                                               |
| Completed: 1                                                                 |
| Overdue: 5                                                                   |
| High Priority: 5                                                             |
| Total Notes: 4                                                               |
+------------------------------------------------------------------------------+
```

## File Structure

### Project Architecture

```mermaid
graph TB
    subgraph "CLI Interfaces"
        MULTI_CLI[multi_agent_assistant.py]
        SINGLE_CLI[assistant.py]
        SIMPLE_CLI[assistant_simple.py]
    end
    
    subgraph "Core System"
        AGENTS[agents.py]
        MODELS[models.py]
        STORAGE[storage.py]
        AI_SERVICE[ai_service.py]
    end
    
    subgraph "Utilities"
        DEMO[multi_agent_demo.py]
        TEST[test_assistant.py]
        EXAMPLES[examples.py]
        SETUP[setup.py]
    end
    
    subgraph "Configuration"
        REQS[requirements.txt]
        README[README.md]
    end
    
    subgraph "Data Storage"
        DATA_DIR[data/]
        TASKS_JSON[tasks.json]
        NOTES_JSON[notes.json]
        MEMORY_JSON[memory.json]
    end
    
    MULTI_CLI --> AGENTS
    SINGLE_CLI --> AGENTS
    SIMPLE_CLI --> AGENTS
    
    AGENTS --> MODELS
    AGENTS --> STORAGE
    AGENTS --> AI_SERVICE
    
    STORAGE --> DATA_DIR
    DATA_DIR --> TASKS_JSON
    DATA_DIR --> NOTES_JSON
    DATA_DIR --> MEMORY_JSON
    
    DEMO --> AGENTS
    TEST --> AGENTS
    EXAMPLES --> AGENTS
    SETUP --> REQS
```

### File Structure

```
├── multi_agent_assistant.py  # Multi-agent CLI interface (recommended)
├── assistant_simple.py       # Windows-compatible CLI interface
├── agents.py                 # Multi-agent system implementation
├── multi_agent_demo.py       # Multi-agent demonstration
├── demo_manager.py           # Demo data management (create/remove)
├── models.py                 # Data models (Task, Note, etc.)
├── storage.py                # JSON-based storage system
├── ai_service.py             # Gemini API integration
├── config.py                 # Configuration and API settings
├── test_assistant.py         # Test suite
├── examples.py               # Usage examples
├── setup.py                  # Setup script
├── setup_api.py              # API setup and testing
├── requirements.txt          # Python dependencies
└── data/                     # Data storage directory (created automatically)
    ├── tasks.json            # Task data storage
    ├── notes.json            # Notes data storage
    └── memory.json           # Agent memory storage
```

## Multi-Agent Features in Detail

### Agent Capabilities Overview

```mermaid
mindmap
  root((Multi-Agent System))
    Task Management Agent
      Task Analysis
        Urgency Scoring
        Complexity Assessment
        Priority Suggestions
      Deadline Management
        Overdue Detection
        Alert Generation
        Reprioritization
      Recommendations
        Action Suggestions
        Context-Based Advice
        Performance Insights
    
    Notes Analysis Agent
      Content Analysis
        Theme Extraction
        Topic Identification
        Sentiment Analysis
      Pattern Recognition
        Cross-Note Patterns
        Trend Identification
        Recurring Themes
      Action Detection
        Action Item Extraction
        Deadline Identification
        Task Relationship Mapping
    
    Scheduling Agent
      Schedule Generation
        Optimal Time Allocation
        Priority-Based Ordering
        Workload Balancing
      Time Estimation
        Complexity-Based Duration
        Historical Analysis
        Buffer Time Calculation
      Resource Management
        Capacity Planning
        Conflict Resolution
        Deadline Optimization
    
    Insights Agent
      Productivity Analysis
        Performance Metrics
        Trend Analysis
        Goal Tracking
      Strategic Planning
        Risk Assessment
        Opportunity Identification
        Strategic Recommendations
      Decision Support
        Data-Driven Insights
        Comparative Analysis
        Predictive Modeling
    
    Agent Coordinator
      Request Management
        Intelligent Routing
        Load Balancing
        Priority Handling
      Communication
        Inter-Agent Messaging
        Context Sharing
        Result Aggregation
      System Management
        Agent Monitoring
        Performance Tracking
        Error Handling
```

### Task Management Agent
- **Task Analysis**: Calculates urgency and complexity scores
- **Priority Suggestions**: AI-powered priority recommendations
- **Deadline Management**: Automatic overdue detection and alerts
- **Task Recommendations**: Suggests actions based on task analysis

### Notes Analysis Agent
- **Content Analysis**: Extracts themes, topics, and sentiment
- **Action Item Detection**: Identifies actionable items in notes
- **Pattern Recognition**: Finds patterns across multiple notes
- **Collection Analysis**: Analyzes note collections for insights

### Scheduling Agent
- **Optimal Scheduling**: Creates AI-generated optimal schedules
- **Time Estimation**: Estimates task duration based on complexity
- **Workload Balancing**: Balances workload across time periods
- **Priority Scheduling**: Schedules based on priority and urgency

### Insights Agent
- **Productivity Analysis**: Analyzes productivity patterns and trends
- **Strategic Recommendations**: Provides strategic advice and insights
- **Risk Assessment**: Identifies potential risks and issues
- **Opportunity Identification**: Finds opportunities for improvement

### Agent Coordinator
- **Request Routing**: Routes requests to appropriate agents
- **Result Synthesis**: Combines results from multiple agents
- **Inter-Agent Communication**: Manages communication between agents
- **Context Sharing**: Shares context and memory between agents

## Setup Script

Run the automated setup:
```bash
python setup.py
```

This will:
- Check Python version compatibility
- Install dependencies
- Create data directory
- Set up environment file
- Run basic tests

## Examples and Testing

```bash
# Run multi-agent demo
python multi_agent_demo.py

# Run single-agent examples
python examples.py

# Run tests
python test_assistant.py

# Manage demo data for testing
python demo_manager.py create    # Load demo data
python demo_manager.py status    # Check current data
python demo_manager.py remove    # Remove demo data
python demo_manager.py cleanup   # Clean up backup files
```

## Demo Data Management

The `demo_manager.py` script provides easy management of demo data for testing and demonstrations:

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `create` | Load demo data for testing | `python demo_manager.py create` |
| `remove` | Remove demo data and restore original | `python demo_manager.py remove` |
| `status` | Show current data status | `python demo_manager.py status` |
| `cleanup` | Remove backup files | `python demo_manager.py cleanup` |

### Demo Data Features

**When you create demo data:**
- ✅ **6 realistic tasks** with different priorities and statuses
- ✅ **5 comprehensive notes** with action items and insights
- ✅ **Automatic backup** of your existing data
- ✅ **AI-ready content** for testing all features

**Demo tasks include:**
- High-priority quarterly report (in progress)
- Medium-priority client presentation (not started)
- Overdue project documentation
- AI integration testing tasks

**Demo notes include:**
- Team meeting discussions with action items
- Client feedback and project updates
- Budget review and timeline changes
- AI testing results and next steps

### Usage Workflow

```bash
# 1. Create demo data for testing
python demo_manager.py create

# 2. Test the multi-agent system
python multi_agent_assistant.py insights
python multi_agent_assistant.py schedule
python multi_agent_assistant.py ask "What should I focus on?"

# 3. Remove demo data when done
python demo_manager.py remove

# 4. Clean up backup files (optional)
python demo_manager.py cleanup
```

## Troubleshooting

### Troubleshooting Flowchart

```mermaid
flowchart TD
    START([Problem Encountered]) --> ENCODING{Unicode Encoding Error?}
    ENCODING -->|Yes| USE_SIMPLE[Use assistant_simple.py]
    ENCODING -->|No| WARNINGS{Google AI Warnings?}
    
    WARNINGS -->|Yes| IGNORE_WARNINGS[Ignore warnings - they're harmless]
    WARNINGS -->|No| AI_SERVICE{AI Service Error?}
    
    AI_SERVICE -->|Yes| CHECK_KEY{API Key Set?}
    CHECK_KEY -->|No| GET_KEY[Get Gemini API Key]
    GET_KEY --> ADD_ENV[Add to .env file]
    ADD_ENV --> RESTART[Restart Assistant]
    CHECK_KEY -->|Yes| CHECK_NETWORK{Network Connection?}
    CHECK_NETWORK -->|No| CHECK_INTERNET[Check Internet Connection]
    CHECK_NETWORK -->|Yes| CHECK_API[Check API Service Status]
    
    AI_SERVICE -->|No| DATA_ISSUE{Data Storage Issue?}
    DATA_ISSUE -->|Yes| CHECK_DATA[Check data/ directory]
    CHECK_DATA --> BACKUP[Backup data files]
    BACKUP --> RECREATE[Recreate data directory]
    
    DATA_ISSUE -->|No| COMMAND_ISSUE{Command Not Working?}
    COMMAND_ISSUE -->|Yes| CHECK_SYNTAX[Check command syntax]
    CHECK_SYNTAX --> CHECK_HELP[Run --help for usage]
    
    COMMAND_ISSUE -->|No| AGENT_ISSUE{Agent Not Responding?}
    AGENT_ISSUE -->|Yes| CHECK_AGENTS[Run agents command]
    CHECK_AGENTS --> RESTART_AGENTS[Restart multi-agent system]
    
    AGENT_ISSUE -->|No| SUCCESS([Problem Resolved])
    
    USE_SIMPLE --> SUCCESS
    IGNORE_WARNINGS --> SUCCESS
    RESTART --> SUCCESS
    CHECK_INTERNET --> SUCCESS
    CHECK_API --> SUCCESS
    RECREATE --> SUCCESS
    CHECK_HELP --> SUCCESS
    RESTART_AGENTS --> SUCCESS
```

### Common Issues and Solutions

#### Windows Encoding Issues
If you encounter Unicode encoding errors on Windows, use `assistant_simple.py` instead of `assistant.py`.

**Solution:**
```bash
# Use Windows-compatible version
python assistant_simple.py --help
```

#### AI Service Unavailable
The assistant works without an API key, but AI features will be disabled. To enable AI features:

1. Get a Gemini API key from Google
2. Add it to your `.env` file
3. Restart the assistant

**Solution:**
```bash
# Create .env file
echo "GEMINI_API_KEY=your_api_key_here" > .env

# Restart the assistant
python multi_agent_assistant.py --help
```

#### Google AI Library Warnings
You may see warnings like "ALTS creds ignored" or "All log messages before absl::InitializeLog". These are harmless warnings from Google's AI libraries and don't affect functionality.

**Solution:**
```bash
# Simply ignore the warnings - they don't affect functionality
python multi_agent_assistant.py --help
```

#### Data Storage Issues
All data is stored in the `data/` directory as JSON files. You can backup this directory to preserve your tasks and notes.

**Solution:**
```bash
# Backup data
cp -r data/ data_backup/

# Restore data
cp -r data_backup/ data/
```

#### Agent Communication Issues
If agents are not responding properly, check the agent status and restart if needed.

**Solution:**
```bash
# Check agent status
python multi_agent_assistant.py agents

# Check communication log
python multi_agent_assistant.py agent-log
```

## Contributing

We welcome contributions to this open-source project! There are many ways you can help improve the AI Personal Assistant Agent:

### How to Contribute

1. **Fork the repository** and create a feature branch
2. **Make your changes** and test them thoroughly
3. **Submit a pull request** with a clear description of your changes
4. **Follow the coding standards** and include tests for new features

### Areas for Contribution

- **New Features**: Calendar integration, email notifications, web interface
- **AI Enhancements**: Additional AI models, improved prompts, better analysis
- **UI/UX**: Mobile app, web interface, better CLI experience
- **Documentation**: Improved README, tutorials, API documentation
- **Testing**: More comprehensive tests, performance benchmarks
- **Bug Fixes**: Report and fix issues you encounter

### Development Setup

```bash
# Clone the repository
git clone <repository-url>
cd ai-personal-assistant

# Install dependencies
pip install -r requirements.txt

# Run tests
python test_assistant.py

# Make your changes and test
python multi_agent_assistant.py --help
```

### Reporting Issues

If you find a bug or have a feature request, please:
1. Check existing issues first
2. Create a new issue with a clear description
3. Include steps to reproduce (for bugs)
4. Provide system information if relevant

## License

This project is open source and available under the MIT License. You are free to:
- Use the code for personal or commercial projects
- Modify and distribute the code
- Contribute improvements back to the community

See the LICENSE file for full details.
