# Multi-Agent Code Generation System

A Cursor-like multi-agent system that helps you create files and folders through natural language requests.

## Features

- 🤖 **Multi-Agent Architecture**: Coordinated agents for different tasks
- 📁 **File & Folder Management**: Create files and directories easily
- 💻 **Code Generation**: Generate code templates for Python and JavaScript
- 💬 **Natural Language Interface**: Interact using plain English
- 📝 **Conversation History**: Track your interactions

## Project Creation Process

This project was built from scratch with the following steps:

### 1. Virtual Environment Setup
- Created a Python virtual environment using `python -m venv venv`
- This isolates project dependencies from the system Python installation

### 2. Project Structure
The project follows a modular architecture:
- **`agents/`** - Contains all agent modules
  - `coordinator.py` - Main orchestrator that routes requests to appropriate agents
  - `file_manager.py` - Handles file and folder creation with natural language parsing
  - `code_generator.py` - Generates code templates for different languages
  - `__init__.py` - Module initialization and exports

### 3. Core Components Built

#### Agent Coordinator (`agents/coordinator.py`)
- Analyzes user requests to determine intent
- Routes requests to appropriate specialized agents
- Maintains conversation history
- Handles request classification (file operations vs code generation)

#### File Manager Agent (`agents/file_manager.py`)
- Parses natural language to extract file/folder names and paths
- Uses regex patterns to identify:
  - Quoted strings (e.g., `"config.json"`)
  - File extensions (e.g., `.py`, `.js`, `.html`)
  - Folder/directory keywords
  - Path structures
- Creates files and directories with proper error handling
- Supports nested directory creation
- Returns detailed success/failure reports

#### Code Generator Agent (`agents/code_generator.py`)
- Detects programming language from request (Python, JavaScript)
- Identifies code type (script, class, function)
- Uses template system for code generation
- Extracts names and parameters from natural language
- Creates files with generated code templates

#### CLI Interface (`main.py`)
- Built with Rich library for beautiful terminal UI
- Interactive prompt system using `rich.prompt.Prompt`
- Colorized output with panels and markdown support
- Handles special commands (help, history, exit)
- Windows console encoding fixes for Unicode support

### 4. Dependencies Installed
- **openai** - For potential future AI integration
- **python-dotenv** - Environment variable management
- **colorama** - Cross-platform colored terminal text
- **rich** - Rich text and beautiful formatting in terminal

### 5. Additional Files
- **`.gitignore`** - Excludes venv, cache files, and IDE files
- **`run.bat`** - Quick start script for Windows
- **`test_system.py`** - Non-interactive test script to verify functionality
- **`README.md`** - Comprehensive documentation

### 6. Key Features Implemented
- Natural language parsing using regex patterns
- Multi-agent coordination pattern
- Error handling and user feedback
- Cross-platform compatibility (Windows/Linux/Mac)
- Unicode support with Windows console fixes

## Installation

1. **Activate the virtual environment**:
   ```bash
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main script:
```bash
python main.py
```

### Example Commands

#### File and Folder Creation Prompts

The system understands various natural language patterns for creating files and folders:

**Basic file creation:**
- `create file example.py`
- `make file config.json`
- `add new file README.md`
- `create a file called main.py`
- `make a file named settings.json`

**Basic folder creation:**
- `make folder src`
- `create folder data`
- `add new folder components`
- `create directory utils`
- `make a folder called tests`
- `create a directory named assets`

**Multiple items in one request:**
- `create file app.py and folder src`
- `make folder data and file config.json`
- `create file main.py, folder src, and file requirements.txt`

**With paths:**
- `create file src/utils/helper.py`
- `make folder src/components`
- `create file config/database.json`

**Quoted names:**
- `create file "my script.py"`
- `make folder "my folder"`
- `add new file "config file.json"`

#### Code Generation Prompts

The system can generate code templates for Python and JavaScript:

**Python scripts:**
- `create a Python script`
- `generate a Python script called app.py`
- `make a Python file named main.py`
- `create Python script`

**Python classes:**
- `generate a Python class called User`
- `create a Python class named Database`
- `make a Python class User`
- `generate Python class called Product`

**Python functions:**
- `create a Python function`
- `generate a Python function called calculate`
- `make a Python function named process_data`

**JavaScript scripts:**
- `create a JavaScript script`
- `generate a JavaScript file called app.js`
- `make a JavaScript script`

**JavaScript classes:**
- `generate a JavaScript class called User`
- `create a JavaScript class named Component`
- `make a JavaScript class Product`

**JavaScript functions:**
- `create a JavaScript function`
- `generate a JavaScript function called handler`

#### System Commands

**Help and information:**
- `help` - Show comprehensive help message with examples
- `history` - Display conversation history (last 10 messages)

**Exit:**
- `exit` - Exit the program gracefully
- `quit` - Alternative exit command
- `q` - Short exit command

#### Prompt Tips

1. **Be specific**: Include file extensions when creating files
   - ✅ Good: `create file app.py`
   - ❌ Vague: `create file app`

2. **Use keywords**: The system recognizes these action words:
   - Create, make, add, new, generate

3. **File vs Folder**: The system auto-detects based on:
   - File extensions (`.py`, `.js`, etc.) = file
   - Keywords like "folder" or "directory" = folder
   - No extension = usually treated as folder

4. **Multiple items**: You can create multiple files/folders in one request
   - `create file main.py and folder src`

5. **Natural language**: The system is flexible with phrasing
   - `create a file called example.py`
   - `make folder src`
   - `add new file config.json`
   - All work the same way!

## Architecture

The system uses a multi-agent architecture pattern where specialized agents handle different types of tasks:

### Agent Flow

```
User Request
    ↓
AgentCoordinator (analyzes intent)
    ↓
    ├─→ FileManagerAgent (for file/folder operations)
    │   └─→ Parses request → Creates files/folders → Returns result
    │
    └─→ CodeGeneratorAgent (for code generation)
        └─→ Detects language/type → Generates code → Creates file → Returns result
```

### Agent Details

1. **AgentCoordinator** (`agents/coordinator.py`)
   - **Purpose**: Main orchestrator that analyzes user requests
   - **Responsibilities**:
     - Intent detection (file operation vs code generation)
     - Request routing to appropriate specialized agent
     - Conversation history management
     - Result aggregation and formatting
   - **Decision Logic**:
     - Keywords like "file", "folder", "directory" → FileManagerAgent
     - Keywords like "code", "class", "function", "script" → CodeGeneratorAgent
     - Falls back to FileManagerAgent for ambiguous requests

2. **FileManagerAgent** (`agents/file_manager.py`)
   - **Purpose**: Handles all file and folder creation operations
   - **Capabilities**:
     - Natural language parsing using regex patterns
     - Extracts file/folder names from various formats
     - Supports quoted strings, file extensions, path structures
     - Creates nested directories automatically
     - Error handling and validation
   - **Parsing Patterns**:
     - Quoted strings: `"filename.py"`
     - File extensions: `.py`, `.js`, `.json`, etc.
     - Keywords: "folder", "directory", "file"
     - Path structures: `src/utils/helper.py`

3. **CodeGeneratorAgent** (`agents/code_generator.py`)
   - **Purpose**: Generates code templates based on user requests
   - **Capabilities**:
     - Language detection (Python, JavaScript)
     - Code type detection (script, class, function)
     - Template-based code generation
     - Name extraction from natural language
     - Automatic file creation with generated code
   - **Supported Templates**:
     - Python: scripts, classes, functions
     - JavaScript: scripts, classes, functions
   - **Template System**: Uses format strings with placeholders for names and descriptions

## Project Structure

```
my_cursor/
├── agents/                      # Agent modules package
│   ├── __init__.py             # Package initialization and exports
│   ├── coordinator.py          # Main coordinator (orchestrates agents)
│   ├── file_manager.py          # File/folder creation agent
│   └── code_generator.py        # Code generation agent
├── main.py                      # Interactive CLI interface
├── test_system.py              # Non-interactive test script
├── requirements.txt             # Python dependencies
├── README.md                   # This documentation
├── .gitignore                  # Git ignore rules
├── run.bat                     # Windows quick start script
└── venv/                       # Virtual environment (created)
```

## How It Works

### Request Processing Flow

1. **User Input**: User types a natural language request in the CLI
2. **Coordinator Analysis**: AgentCoordinator analyzes the request for keywords and intent
3. **Agent Selection**: Based on detected keywords, routes to:
   - FileManagerAgent for file/folder operations
   - CodeGeneratorAgent for code generation
4. **Request Parsing**: Selected agent parses the request using regex patterns
5. **Action Execution**: Agent performs the requested action (create file/folder, generate code)
6. **Result Return**: Agent returns success/failure status with detailed message
7. **User Feedback**: CLI displays formatted result to user

### Natural Language Parsing

The system uses multiple regex patterns to extract information:

- **Quoted strings**: `"filename.py"` → extracts `filename.py`
- **File extensions**: `.py`, `.js`, `.json` → identifies as file
- **Keywords**: "folder", "directory" → identifies as folder
- **Action words**: "create", "make", "add", "new", "generate"
- **Path structures**: `src/utils/file.py` → creates nested directories

### Error Handling

- File already exists: Returns error message (won't overwrite)
- Invalid paths: Catches exceptions and returns user-friendly errors
- Parsing failures: Falls back to simpler parsing methods
- Unicode issues: Fixed for Windows console compatibility

## Requirements

- **Python 3.7+** (tested with Python 3.14)
- **Operating System**: Windows, Linux, or macOS
- See `requirements.txt` for package dependencies:
  - `openai>=1.0.0` - For potential future AI integration
  - `python-dotenv>=1.0.0` - Environment variable management
  - `colorama>=0.4.6` - Cross-platform terminal colors
  - `rich>=13.0.0` - Rich terminal formatting and UI

## Quick Start

1. **Clone or navigate to the project directory**

2. **Activate virtual environment**:
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the system**:
   ```bash
   python main.py
   ```
   
   Or use the quick start script (Windows):
   ```bash
   run.bat
   ```

5. **Start creating files and folders**:
   - Type `help` to see available commands
   - Try: `create file example.py`
   - Try: `make folder src`
   - Type `exit` when done

## Testing

Run the test script to verify the system works:
```bash
python test_system.py
```

This will test:
- File creation
- Folder creation
- Code generation

## Troubleshooting

### Unicode/Encoding Errors
- The system includes Windows console encoding fixes
- If you see encoding errors, ensure you're using the virtual environment's Python

### Import Errors
- Make sure the virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`

### File Creation Fails
- Check file permissions in the current directory
- Ensure the path doesn't contain invalid characters
- The system won't overwrite existing files (returns error instead)

## Future Enhancements

Potential improvements:
- AI-powered code generation using OpenAI API
- Support for more programming languages
- File content editing capabilities
- Project scaffolding templates
- Git integration for version control
- Web interface option

## License

MIT

