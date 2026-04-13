# DevPrompt - AI Prompt Builder for Developers

A modern React web application that helps developers convert simple inputs into detailed, structured prompts for AI models.

## Features

- **9 Prompt Types**: Code Generation, Code Review, Debugging, Refactoring, Documentation, Architecture Design, Testing, Optimization, Security Review
- **15+ Languages**: Python, JavaScript, TypeScript, Java, C#, C++, Go, Rust, Ruby, PHP, Swift, Kotlin, SQL, Bash, HTML/CSS
- **18+ Frameworks**: Django, Flask, FastAPI, React, Vue, Angular, Next.js, NestJS, Spring Boot, Laravel, and more
- **4 Experience Levels**: Beginner, Intermediate, Advanced, Expert
- **4 Detail Levels**: Brief, Medium, Detailed, Comprehensive
- **Smart Analyze**: Automatically detects prompt type, language, and framework from natural language input
- **Additional Context Options**: Include code snippets, constraints, examples, error logs, project context, output format
- **Export Options**: Copy to clipboard or save to file
- **Modern Dark UI**: Sleek, developer-friendly interface

## Installation

### Prerequisites
- Node.js 18+ and npm

### Setup

```bash
# Navigate to react-app directory
cd react-app

# Install dependencies
npm install
```

### Running the App

```bash
# Development mode
npm run dev

# Production build
npm run build
```

The app will be available at `http://localhost:5173`

## Usage

1. **Smart Analyze (Recommended)**: Type your request in natural language and click "Smart Analyze" to automatically detect:
   - Prompt type (code generation, debugging, review, etc.)
   - Programming language
   - Framework

2. **Manual Selection**: Or manually configure:
   - Choose prompt type
   - Select language and framework
   - Set experience and detail levels
   - Add optional context (code, constraints, examples, etc.)

3. **Generate**: Click "Generate Prompt" to create a structured prompt

4. **Export**: Copy to clipboard or save to file

## Project Structure

```
react-app/
├── index.html              # Entry HTML
├── package.json            # Dependencies
├── src/
│   ├── App.jsx            # Main React component
│   ├── App.css             # Component styles
│   ├── main.jsx           # React entry point
│   └── index.css          # Global styles
└── dist/                  # Production build
```

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **CSS3** - Custom styling with CSS variables

## Example

Input: "create a REST API for user authentication with JWT in FastAPI"

Smart Analyze will detect:
- Prompt Type: Code Generation
- Language: Python
- Framework: FastAPI

And generate a comprehensive prompt with:
- Expert role definition
- Context (language, framework, experience level)
- Task requirements (error handling, best practices)
- Output format
- Additional instructions

## License

MIT
