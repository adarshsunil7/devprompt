import customtkinter as ctk
from tkinter import filedialog, messagebox
import pyperclip
import re
from typing import Optional, Dict, List, Tuple


class PromptType:
    CODE_GENERATION = "Code Generation"
    CODE_REVIEW = "Code Review"
    DEBUGGING = "Debugging"
    REFACTORING = "Refactoring"
    DOCUMENTATION = "Documentation"
    ARCHITECTURE = "Architecture Design"
    TESTING = "Testing"
    OPTIMIZATION = "Performance Optimization"
    SECURITY = "Security Review"


class Language:
    PYTHON = "Python"
    JAVASCRIPT = "JavaScript"
    TYPESCRIPT = "TypeScript"
    JAVA = "Java"
    CSHARP = "C#"
    CPP = "C++"
    GO = "Go"
    RUST = "Rust"
    RUBY = "Ruby"
    PHP = "PHP"
    SWIFT = "Swift"
    KOTLIN = "Kotlin"
    SQL = "SQL"
    BASH = "Bash/Shell"
    HTML_CSS = "HTML/CSS"
    OTHER = "Other"


class Framework:
    NONE = "None"
    DJANGO = "Django"
    FLASK = "Flask"
    FASTAPI = "FastAPI"
    REACT = "React"
    VUE = "Vue.js"
    ANGULAR = "Angular"
    NEXTJS = "Next.js"
    NESTJS = "NestJS"
    SPRING = "Spring Boot"
    LARAVEL = "Laravel"
    ASPNET = "ASP.NET"
    RAILS = "Ruby on Rails"
    EXPRESS = "Express.js"
    SPRINGBOOT = "Spring Boot"
    FLUTTER = "Flutter"
    NEXT = "Next.js"
    SVELTE = "Svelte"
    DOTNET = ".NET"
    OTHER = "Other"


class PromptBuilderApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("DevPrompt - AI Prompt Builder for Developers")
        self.geometry("1200x900")
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.prompt_type_var = ctk.StringVar(value=PromptType.CODE_GENERATION)
        self.language_var = ctk.StringVar(value=Language.PYTHON)
        self.framework_var = ctk.StringVar(value=Framework.NONE)
        self.experience_var = ctk.StringVar(value="Intermediate")
        self.detail_level_var = ctk.StringVar(value="Medium")
        
        self.create_widgets()
    
    def create_widgets(self):
        main_container = ctk.CTkFrame(self, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(
            main_container,
            text="DevPrompt - AI Prompt Builder",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=(0, 20))
        
        content_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        content_frame.pack(fill="both", expand=True)
        
        left_panel = ctk.CTkFrame(content_frame)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        right_panel = ctk.CTkFrame(content_frame)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        self.create_input_section(left_panel)
        self.create_output_section(right_panel)
    
    def create_input_section(self, parent):
        input_frame = ctk.CTkFrame(parent)
        input_frame.pack(fill="both", expand=True)
        
        input_label = ctk.CTkLabel(
            input_frame,
            text="Input",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        input_label.pack(anchor="w", padx=15, pady=(15, 10))
        
        self.create_option_row(
            input_frame,
            "Prompt Type:",
            ctk.CTkOptionMenu(
                input_frame,
                variable=self.prompt_type_var,
                values=[
                    PromptType.CODE_GENERATION,
                    PromptType.CODE_REVIEW,
                    PromptType.DEBUGGING,
                    PromptType.REFACTORING,
                    PromptType.DOCUMENTATION,
                    PromptType.ARCHITECTURE,
                    PromptType.TESTING,
                    PromptType.OPTIMIZATION,
                    PromptType.SECURITY,
                ],
                width=200
            )
        )
        
        self.create_option_row(
            input_frame,
            "Language:",
            ctk.CTkOptionMenu(
                input_frame,
                variable=self.language_var,
                values=[
                    Language.PYTHON, Language.JAVASCRIPT, Language.TYPESCRIPT,
                    Language.JAVA, Language.CSHARP, Language.CPP, Language.GO,
                    Language.RUST, Language.RUBY, Language.PHP, Language.SWIFT,
                    Language.KOTLIN, Language.SQL, Language.BASH, Language.HTML_CSS,
                    Language.OTHER
                ],
                width=200
            )
        )
        
        self.create_option_row(
            input_frame,
            "Framework:",
            ctk.CTkOptionMenu(
                input_frame,
                variable=self.framework_var,
                values=[
                    Framework.NONE, Framework.DJANGO, Framework.FLASK,
                    Framework.FASTAPI, Framework.REACT, Framework.VUE,
                    Framework.ANGULAR, Framework.NEXTJS, Framework.NESTJS,
                    Framework.SPRING, Framework.LARAVEL, Framework.ASPNET,
                    Framework.RAILS, Framework.EXPRESS, Framework.SPRINGBOOT,
                    Framework.FLUTTER, Framework.NEXT, Framework.SVELTE,
                    Framework.DOTNET, Framework.OTHER
                ],
                width=200
            )
        )
        
        self.create_option_row(
            input_frame,
            "Experience Level:",
            ctk.CTkOptionMenu(
                input_frame,
                variable=self.experience_var,
                values=["Beginner", "Intermediate", "Advanced", "Expert"],
                width=200
            )
        )
        
        self.create_option_row(
            input_frame,
            "Detail Level:",
            ctk.CTkOptionMenu(
                input_frame,
                variable=self.detail_level_var,
                values=["Brief", "Medium", "Detailed", "Comprehensive"],
                width=200
            )
        )
        
        self.create_checkbox_section(input_frame)
        
        input_text_label = ctk.CTkLabel(
            input_frame,
            text="Describe what you want:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        input_text_label.pack(anchor="w", padx=15, pady=(15, 5))
        
        self.input_text = ctk.CTkTextbox(input_frame, height=120, wrap="word")
        self.input_text.pack(fill="x", padx=15, pady=(0, 5))
        
        self.suggestion_label = ctk.CTkLabel(
            input_frame,
            text="",
            text_color="cyan",
            font=ctk.CTkFont(size=12)
        )
        self.suggestion_label.pack(anchor="w", padx=15, pady=(0, 5))
        
        button_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        button_frame.pack(fill="x", padx=15, pady=(5, 10))
        
        generate_btn = ctk.CTkButton(
            button_frame,
            text="Generate Prompt",
            command=self.generate_prompt,
            width=150,
            height=35
        )
        generate_btn.pack(side="left", padx=(0, 10))
        
        analyze_btn = ctk.CTkButton(
            button_frame,
            text="Smart Analyze",
            command=self.smart_analyze,
            width=120,
            height=35,
            fg_color="purple"
        )
        analyze_btn.pack(side="left", padx=(0, 10))
        
        clear_btn = ctk.CTkButton(
            button_frame,
            text="Clear",
            command=self.clear_all,
            width=100,
            height=35,
            fg_color="gray"
        )
        clear_btn.pack(side="left")
    
    def create_option_row(self, parent, label_text, widget):
        row_frame = ctk.CTkFrame(parent, fg_color="transparent")
        row_frame.pack(fill="x", padx=15, pady=5)
        
        label = ctk.CTkLabel(row_frame, text=label_text, width=140, anchor="w")
        label.pack(side="left")
        
        widget.pack(side="left")
    
    def create_checkbox_section(self, parent):
        checkbox_frame = ctk.CTkFrame(parent)
        checkbox_frame.pack(fill="x", padx=15, pady=10)
        
        checkbox_label = ctk.CTkLabel(
            checkbox_frame,
            text="Additional Context:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        checkbox_label.pack(anchor="w", pady=(0, 5))
        
        checkbox_columns_frame = ctk.CTkFrame(checkbox_frame, fg_color="transparent")
        checkbox_columns_frame.pack(fill="x")
        
        left_checkboxes = ctk.CTkFrame(checkbox_columns_frame, fg_color="transparent")
        left_checkboxes.pack(side="left", expand=True)
        
        right_checkboxes = ctk.CTkFrame(checkbox_columns_frame, fg_color="transparent")
        right_checkboxes.pack(side="right", expand=True)
        
        self.include_code = ctk.CTkCheckBox(left_checkboxes, text="Include Code Snippet")
        self.include_code.pack(anchor="w", pady=2)
        
        self.include_constraints = ctk.CTkCheckBox(left_checkboxes, text="Include Constraints")
        self.include_constraints.pack(anchor="w", pady=2)
        
        self.include_examples = ctk.CTkCheckBox(left_checkboxes, text="Include Examples")
        self.include_examples.pack(anchor="w", pady=2)
        
        self.include_error_logs = ctk.CTkCheckBox(right_checkboxes, text="Include Error Logs")
        self.include_error_logs.pack(anchor="w", pady=2)
        
        self.include_context = ctk.CTkCheckBox(right_checkboxes, text="Project Context")
        self.include_context.pack(anchor="w", pady=2)
        
        self.include_format = ctk.CTkCheckBox(right_checkboxes, text="Output Format")
        self.include_format.pack(anchor="w", pady=2)
    
    def create_output_section(self, parent):
        output_frame = ctk.CTkFrame(parent)
        output_frame.pack(fill="both", expand=True)
        
        output_label = ctk.CTkLabel(
            output_frame,
            text="Generated Prompt",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        output_label.pack(anchor="w", padx=15, pady=(15, 10))
        
        self.output_text = ctk.CTkTextbox(output_frame, wrap="word")
        self.output_text.pack(fill="both", expand=True, padx=15, pady=(0, 10))
        
        button_frame = ctk.CTkFrame(output_frame, fg_color="transparent")
        button_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        copy_btn = ctk.CTkButton(
            button_frame,
            text="Copy to Clipboard",
            command=self.copy_to_clipboard,
            width=150,
            height=35
        )
        copy_btn.pack(side="left", padx=(0, 10))
        
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save to File",
            command=self.save_to_file,
            width=150,
            height=35,
            fg_color="green"
        )
        save_btn.pack(side="left")
    
    def smart_analyze(self):
        user_input = self.input_text.get("1.0", "end-1c").strip().lower()
        
        if not user_input:
            messagebox.showwarning("Warning", "Please enter what you want to do.")
            return
        
        detected_type, type_confidence = self._detect_prompt_type(user_input)
        detected_lang, lang_confidence = self._detect_language(user_input)
        detected_framework, fw_confidence = self._detect_framework(user_input)
        
        suggestions = []
        changes_made = []
        
        if type_confidence > 0.5:
            self.prompt_type_var.set(detected_type)
            changes_made.append(f"Prompt Type: {detected_type}")
        
        if lang_confidence > 0.5:
            self.language_var.set(detected_lang)
            changes_made.append(f"Language: {detected_lang}")
        
        if fw_confidence > 0.5:
            self.framework_var.set(detected_framework)
            changes_made.append(f"Framework: {detected_framework}")
        
        if self.include_code.get():
            code_snippet = self._extract_code_snippet(user_input)
            if code_snippet:
                self._prefill_code_placeholder(code_snippet)
                changes_made.append("Extracted code snippet")
        
        if self._detect_error_context(user_input):
            self.include_error_logs.select()
            changes_made.append("Enabled error logs context")
        
        if changes_made:
            self.suggestion_label.configure(text=f"Detected: {', '.join(changes_made)}")
        else:
            self.suggestion_label.configure(text="No specific patterns detected. Using defaults.")
        
        self.generate_prompt()
    
    def _detect_prompt_type(self, text: str) -> Tuple[str, float]:
        keywords = {
            PromptType.CODE_GENERATION: {
                'keywords': ['create', 'write', 'generate', 'build', 'implement', 'make', 'develop', 'add', 'new function', 'new feature'],
                'weight': 1.0
            },
            PromptType.CODE_REVIEW: {
                'keywords': ['review', 'check', 'analyze', 'audit', 'assess', 'evaluate', 'look at', 'examine', 'improve'],
                'weight': 0.9
            },
            PromptType.DEBUGGING: {
                'keywords': ['debug', 'fix', 'error', 'bug', 'issue', 'not working', 'crash', 'exception', 'failed', 'problem', 'broken'],
                'weight': 0.95
            },
            PromptType.REFACTORING: {
                'keywords': ['refactor', 'restructure', 'reorganize', 'clean up', 'simplify', 'optimize code', 'improve structure'],
                'weight': 0.9
            },
            PromptType.DOCUMENTATION: {
                'keywords': ['document', 'docs', 'comment', 'explain', 'readme', 'api docs', 'specification'],
                'weight': 0.9
            },
            PromptType.TESTING: {
                'keywords': ['test', 'unit test', 'integration test', 'test case', 'coverage', 'pytest', 'jest'],
                'weight': 0.95
            },
            PromptType.OPTIMIZATION: {
                'keywords': ['optimize', 'performance', 'speed', 'slow', 'efficient', 'memory', 'faster'],
                'weight': 0.9
            },
            PromptType.SECURITY: {
                'keywords': ['security', 'vulnerability', 'hack', 'injection', 'xss', 'csrf', 'auth', 'permission', 'secure'],
                'weight': 0.95
            },
            PromptType.ARCHITECTURE: {
                'keywords': ['architecture', 'design', 'system design', 'microservice', 'scalable', 'infrastructure'],
                'weight': 0.85
            }
        }
        
        scores = {}
        for ptype, data in keywords.items():
            score = sum(1 for kw in data['keywords'] if kw in text)
            if score > 0:
                scores[ptype] = score * data['weight']
        
        if scores:
            best_type = max(scores, key=scores.get)
            max_score = scores[best_type]
            confidence = min(max_score / 2.0, 1.0)
            return best_type, confidence
        
        return PromptType.CODE_GENERATION, 0.0
    
    def _detect_language(self, text: str) -> Tuple[str, float]:
        language_patterns = {
            Language.PYTHON: ['python', 'pandas', 'django', 'flask', 'fastapi', 'numpy', 'pytorch', 'tensorflow', '.py'],
            Language.JAVASCRIPT: ['javascript', 'js', 'node', 'nodejs', 'npm', 'express', 'react', 'vue', 'angular', '.js'],
            Language.TYPESCRIPT: ['typescript', 'ts', '.ts', '.tsx'],
            Language.JAVA: ['java', 'spring', 'maven', 'gradle', '.java'],
            Language.CSHARP: ['c#', 'csharp', '.net', 'dotnet', 'asp.net', 'nuget'],
            Language.CPP: ['c++', 'cpp', 'cplusplus', '.cpp', '.hpp'],
            Language.GO: ['golang', 'go ', 'go program', '.go'],
            Language.RUST: ['rust', '.rs'],
            Language.RUBY: ['ruby', 'rails', 'rake', '.rb'],
            Language.PHP: ['php', 'laravel', '.php'],
            Language.SWIFT: ['swift', 'ios', 'xcode', '.swift'],
            Language.KOTLIN: ['kotlin', 'android', '.kt'],
            Language.SQL: ['sql', 'mysql', 'postgresql', 'postgres', 'mongodb', 'database', 'query'],
            Language.BASH: ['bash', 'shell', 'sh', 'zsh', 'script', 'cli', 'command line'],
            Language.HTML_CSS: ['html', 'css', 'sass', 'scss', 'tailwind', 'bootstrap']
        }
        
        for lang, patterns in language_patterns.items():
            for pattern in patterns:
                if pattern in text:
                    return lang, 0.9
        
        return Language.PYTHON, 0.0
    
    def _detect_framework(self, text: str) -> Tuple[str, float]:
        framework_patterns = {
            Framework.DJANGO: ['django', 'drf', 'django rest'],
            Framework.FLASK: ['flask'],
            Framework.FASTAPI: ['fastapi'],
            Framework.REACT: ['react', 'reactjs'],
            Framework.NEXTJS: ['nextjs', 'next.js', 'next js'],
            Framework.VUE: ['vue', 'vuejs', 'vue.js'],
            Framework.ANGULAR: ['angular'],
            Framework.NESTJS: ['nestjs', 'nest.js'],
            Framework.EXPRESS: ['express', 'expressjs'],
            Framework.SPRINGBOOT: ['spring', 'spring boot', 'springboot'],
            Framework.LARAVEL: ['laravel', 'php artisan'],
            Framework.FLUTTER: ['flutter', 'dart'],
            Framework.RAILS: ['rails', 'ruby on rails'],
            Framework.SVELTE: ['svelte', 'sveltekit'],
            Framework.DOTNET: ['asp.net', '.net core', 'dotnet']
        }
        
        for fw, patterns in framework_patterns.items():
            for pattern in patterns:
                if pattern in text:
                    return fw, 0.9
        
        return Framework.NONE, 0.0
    
    def _detect_error_context(self, text: str) -> bool:
        error_keywords = ['error', 'exception', 'bug', 'issue', 'not working', 'failed', 'crash', 'traceback']
        return any(kw in text for kw in error_keywords)
    
    def _extract_code_snippet(self, text: str) -> Optional[str]:
        code_patterns = [
            r'```[\s\S]*?```',
            r'`[^`]+`',
            r'def \w+\([^)]*\):',
            r'function\s+\w+\s*\(',
            r'class\s+\w+',
            r'const\s+\w+\s*=',
            r'let\s+\w+\s*=',
            r'import\s+.*from'
        ]
        
        for pattern in code_patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)
        
        return None
    
    def _prefill_code_placeholder(self, code: str):
        pass
    
    def generate_prompt(self):
        prompt_type = self.prompt_type_var.get()
        language = self.language_var.get()
        framework = self.framework_var.get()
        experience = self.experience_var.get()
        detail_level = self.detail_level_var.get()
        user_input = self.input_text.get("1.0", "end-1c").strip()
        
        if not user_input:
            messagebox.showwarning("Warning", "Please enter what you want to do.")
            return
        
        final_prompt = self._build_prompt(prompt_type, language, framework, experience, detail_level, user_input)
        
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", final_prompt)
    
    def _build_prompt(self, prompt_type: str, language: str, framework: str, 
                      experience: str, detail_level: str, user_input: str) -> str:
        sections = []
        
        sections.append(self._build_system_section(prompt_type, language, framework))
        
        sections.append(self._build_context_section(language, framework, experience, detail_level))
        
        sections.append(self._build_task_section(prompt_type, user_input))
        
        if self.include_code.get():
            sections.append(self._build_code_section())
        
        if self.include_error_logs.get():
            sections.append(self._build_error_section())
        
        if self.include_constraints.get():
            sections.append(self._build_constraints_section(prompt_type))
        
        if self.include_examples.get():
            sections.append(self._build_examples_section(prompt_type, language))
        
        if self.include_context.get():
            sections.append(self._build_project_context_section())
        
        if self.include_format.get():
            sections.append(self._build_format_section(prompt_type))
        
        sections.append(self._build_closing_section(detail_level))
        
        return "\n\n".join(filter(None, sections))
    
    def _build_system_section(self, prompt_type: str, language: str, framework: str) -> str:
        role_templates = {
            PromptType.CODE_GENERATION: "You are an expert {lang} software engineer with deep knowledge of design patterns, clean code principles, and industry best practices.",
            PromptType.CODE_REVIEW: "You are a senior {lang} code reviewer with expertise in code quality, security, performance, and maintainability. You have extensive experience with code reviews and identifying potential issues.",
            PromptType.DEBUGGING: "You are a {lang} debugging expert with strong problem-solving skills. You excel at identifying root causes of issues and providing clear explanations.",
            PromptType.REFACTORING: "You are a {lang} refactoring specialist focused on improving code quality while maintaining functionality. You follow SOLID principles and clean code guidelines.",
            PromptType.DOCUMENTATION: "You are a technical writer specializing in {lang} documentation. You create clear, comprehensive, and well-structured documentation.",
            PromptType.ARCHITECTURE: "You are a software architect with deep expertise in {lang} system design, scalability patterns, and modern architectural approaches.",
            PromptType.TESTING: "You are a QA engineer specializing in {lang} testing. You have extensive experience with unit testing, integration testing, and test-driven development.",
            PromptType.OPTIMIZATION: "You are a performance engineer with deep {lang} optimization experience. You understand profiling, benchmarking, and efficient algorithm design.",
            PromptType.SECURITY: "You are a security expert specializing in {lang} application security. You understand common vulnerabilities, secure coding practices, and security testing."
        }
        
        role = role_templates.get(prompt_type, role_templates[PromptType.CODE_GENERATION]).format(lang=language)
        
        if framework != Framework.NONE:
            role += f" You have specific experience with {framework}."
        
        return f"<SYSTEM>\n{role}\n</SYSTEM>"
    
    def _build_context_section(self, language: str, framework: str, experience: str, detail_level: str) -> str:
        context_items = [
            f"Programming Language: {language}",
            f"Framework/Library: {framework if framework != Framework.NONE else 'Standard library only'}",
            f"Target Developer Level: {experience}",
            f"Response Detail Level: {detail_level}"
        ]
        
        detail_descriptions = {
            "Brief": "Concise answer with essential information only",
            "Medium": "Balanced response with key details and brief explanations",
            "Detailed": "Thorough response with comprehensive explanations and reasoning",
            "Comprehensive": "In-depth response covering all aspects, edge cases, best practices, and practical examples"
        }
        
        context_items.append(f"Response Style: {detail_descriptions.get(detail_level)}")
        
        return f"<CONTEXT>\n" + "\n".join(f"- {item}" for item in context_items) + "\n</CONTEXT>"
    
    def _build_task_section(self, prompt_type: str, user_input: str) -> str:
        action_templates = {
            PromptType.CODE_GENERATION: "Task: Write {task}",
            PromptType.CODE_REVIEW: "Task: Review {task}",
            PromptType.DEBUGGING: "Task: Help me debug {task}",
            PromptType.REFACTORING: "Task: Refactor {task}",
            PromptType.DOCUMENTATION: "Task: Create documentation for {task}",
            PromptType.ARCHITECTURE: "Task: Design the architecture for {task}",
            PromptType.TESTING: "Task: Write comprehensive tests for {task}",
            PromptType.OPTIMIZATION: "Task: Optimize {task}",
            PromptType.SECURITY: "Task: Review the security of {task}"
        }
        
        quality_requirements = {
            PromptType.CODE_GENERATION: [
                "Follows language-specific idioms and best practices",
                "Includes proper error handling and edge case management",
                "Is efficient, maintainable, and well-structured",
                "Includes necessary imports and dependencies"
            ],
            PromptType.CODE_REVIEW: [
                "Identifies bugs, security issues, and potential problems",
                "Evaluates code quality, readability, and maintainability",
                "Suggests specific improvements with explanations",
                "Assesses adherence to best practices and coding standards"
            ],
            PromptType.DEBUGGING: [
                "Identifies the root cause of the issue",
                "Explains why the issue occurs",
                "Provides working solution with explanation",
                "Suggests preventive measures"
            ],
            PromptType.REFACTORING: [
                "Improves code readability and maintainability",
                "Preserves existing functionality",
                "Follows SOLID principles and design patterns",
                "Minimizes breaking changes"
            ],
            PromptType.DOCUMENTATION: [
                "Is clear, concise, and comprehensive",
                "Includes usage examples and code snippets",
                "Documents all parameters, return values, and side effects",
                "Follows standard documentation formats"
            ],
            PromptType.ARCHITECTURE: [
                "Is scalable and can handle growth",
                "Follows separation of concerns and loose coupling",
                "Considers maintainability and testability",
                "Includes appropriate technology choices"
            ],
            PromptType.TESTING: [
                "Covers both happy path and edge cases",
                "Follows testing best practices (AAA pattern)",
                "Includes both unit and integration tests where appropriate",
                "Provides good test coverage"
            ],
            PromptType.OPTIMIZATION: [
                "Improves performance metrics significantly",
                "Maintains code readability and maintainability",
                "Includes before/after performance comparisons",
                "Does not introduce unnecessary complexity"
            ],
            PromptType.SECURITY: [
                "Identifies potential vulnerabilities and security risks",
                "Provides specific mitigation strategies",
                "Follows secure coding best practices",
                "Includes security testing recommendations"
            ]
        }
        
        task_text = action_templates.get(prompt_type, "Task: {task}").format(task=user_input)
        requirements = quality_requirements.get(prompt_type, [])
        
        section = f"<TASK>\n{task_text}\n\nRequirements:\n" + "\n".join(f"- {req}" for req in requirements) + "\n</TASK>"
        
        return section
    
    def _build_code_section(self) -> str:
        return """<CODE>
Please provide your code here:

```
# Paste your code here
```
</CODE>"""
    
    def _build_error_section(self) -> str:
        return """<ERROR_LOGS>
Paste any error messages, stack traces, or logs here:

```
# Paste error logs here
```
</ERROR_LOGS>"""
    
    def _build_constraints_section(self, prompt_type: str) -> str:
        base_constraints = [
            "Must be production-ready (no TODO placeholders)",
            "Follows the project's coding standards",
            "Is backward compatible where applicable"
        ]
        
        type_specific_constraints = {
            PromptType.CODE_GENERATION: [
                "Uses modern language features",
                "Follows DRY (Don't Repeat Yourself) principle"
            ],
            PromptType.CODE_REVIEW: [
                "Prioritizes critical issues first",
                "Provides actionable recommendations"
            ],
            PromptType.DEBUGGING: [
                "Root cause analysis is accurate and complete",
                "Solution addresses the underlying issue"
            ],
            PromptType.REFACTORING: [
                "No functionality is changed",
                "Tests still pass after refactoring"
            ],
            PromptType.TESTING: [
                "Tests are isolated and independent",
                "No test depends on execution order"
            ]
        }
        
        constraints = base_constraints + type_specific_constraints.get(prompt_type, [])
        
        return "<CONSTRAINTS>\n" + "\n".join(f"- {c}" for c in constraints) + "\n</CONSTRAINTS>"
    
    def _build_examples_section(self, prompt_type: str, language: str) -> str:
        return f"""<EXAMPLES>
Include practical examples in {language}:

Example 1 (Expected Input/Output):
```
# Example here
```

Example 2 (Edge Case):
```
# Edge case example
```
</EXAMPLES>"""
    
    def _build_project_context_section(self) -> str:
        return """<PROJECT_CONTEXT>
Provide information about your project:

- Project Type: [WEB_APP | MOBILE_APP | CLI_TOOL | API_SERVICE | LIBRARY | OTHER]
- Architecture Style: [MONOLITHIC | MICROSERVICE | SERVERLESS | OTHER]
- Database: [POSTGRESQL | MONGODB | MYSQL | REDIS | NONE]
- Deployment: [AWS | GCP | AZURE | DOCKER | KUBERNETES | LOCAL]
- Other Dependencies: [List significant libraries or services]
</PROJECT_CONTEXT>"""
    
    def _build_format_section(self, prompt_type: str) -> str:
        format_templates = {
            PromptType.CODE_GENERATION: """<OUTPUT_FORMAT>
1. Complete Code Solution
   - Full implementation with all necessary code
   - Well-commented sections for complex logic

2. Explanation
   - Brief overview of the approach
   - Key design decisions and why

3. Usage Example
   - How to use the code
   - Required imports/setup

4. Testing Instructions
   - How to verify the solution works
</OUTPUT_FORMAT>""",
            
            PromptType.CODE_REVIEW: """<OUTPUT_FORMAT>
1. Summary
   - Overall assessment (2-3 sentences)

2. Critical Issues [HIGH PRIORITY]
   - List of issues that need immediate attention

3. Major Issues [SHOULD FIX]
   - Important improvements needed

4. Minor Issues [NICE TO HAVE]
   - Suggestions for further improvement

5. Positive Aspects
   - What was done well
</OUTPUT_FORMAT>""",
            
            PromptType.DEBUGGING: """<OUTPUT_FORMAT>
1. Root Cause Analysis
   - Why the bug is occurring
   - Technical explanation

2. Solution
   - Fixed code with changes highlighted

3. Verification
   - How to confirm the fix works

4. Prevention
   - How to prevent similar issues
</OUTPUT_FORMAT>""",
            
            PromptType.REFACTORING: """<OUTPUT_FORMAT>
1. Current Issues
   - Problems with the current code

2. Proposed Changes
   - Refactored code with explanation

3. Benefits
   - What improvements this makes

4. Risks
   - Potential issues or breaking changes
</OUTPUT_FORMAT>""",
            
            PromptType.DOCUMENTATION: """<OUTPUT_FORMAT>
1. Overview
   - Brief description of the component

2. API Reference
   - All methods/parameters documented

3. Usage Examples
   - Multiple examples from simple to advanced

4. Notes
   - Important considerations or caveats
</OUTPUT_FORMAT>""",
            
            PromptType.ARCHITECTURE: """<OUTPUT_FORMAT>
1. Architecture Diagram
   - Visual representation (text-based)

2. Component Breakdown
   - Description of each component

3. Data Flow
   - How data moves through the system

4. Technology Stack
   - Recommended technologies with rationale

5. Pros/Cons
   - Tradeoffs of this approach
</OUTPUT_FORMAT>""",
            
            PromptType.TESTING: """<OUTPUT_FORMAT>
1. Test Cases
   - List of all test scenarios

2. Test Implementation
   - Complete test code

3. Coverage Report
   - What percentage is covered

4. Edge Cases
   - Special scenarios to test
</OUTPUT_FORMAT>""",
            
            PromptType.OPTIMIZATION: """<OUTPUT_FORMAT>
1. Current Performance
   - Benchmark/metrics before

2. Bottlenecks Identified
   - What is causing slow performance

3. Optimized Solution
   - Improved code

4. Performance After
   - Benchmark/metrics after

5. Tradeoffs
   - Any compromises made
</OUTPUT_FORMAT>""",
            
            PromptType.SECURITY: """<OUTPUT_FORMAT>
1. Security Assessment
   - Overall security posture

2. Vulnerabilities Found
   - List with severity levels

3. Risk Analysis
   - Impact of each vulnerability

4. Mitigation Strategies
   - How to fix each issue

5. Security Best Practices
   - Recommendations for the future
</OUTPUT_FORMAT>"""
        }
        
        return format_templates.get(prompt_type, "<OUTPUT_FORMAT>\nProvide your response in a clear, structured format.\n</OUTPUT_FORMAT>")
    
    def _build_closing_section(self, detail_level: str) -> str:
        base_instructions = [
            "Think step by step before providing your response",
            "Ask clarifying questions if the requirements are ambiguous",
            "Provide working, production-ready code/solutions"
        ]
        
        if detail_level in ["Detailed", "Comprehensive"]:
            base_instructions.extend([
                "Consider edge cases and error conditions",
                "Suggest alternative approaches where applicable",
                "Include relevant warnings or cautions"
            ])
        
        if detail_level == "Comprehensive":
            base_instructions.extend([
                "Include references to documentation or resources",
                "Mention common pitfalls to avoid",
                "Suggest related best practices"
            ])
        
        return "<INSTRUCTIONS>\n" + "\n".join(f"- {inst}" for inst in base_instructions) + "\n</INSTRUCTIONS>"
    
    def copy_to_clipboard(self):
        content = self.output_text.get("1.0", "end-1c")
        if content.strip():
            pyperclip.copy(content)
            messagebox.showinfo("Success", "Prompt copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No content to copy. Generate a prompt first.")
    
    def save_to_file(self):
        content = self.output_text.get("1.0", "end-1c")
        if not content.strip():
            messagebox.showwarning("Warning", "No content to save. Generate a prompt first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Prompt"
        )
        
        if file_path:
            try:
                with open(file_path, "w") as f:
                    f.write(content)
                messagebox.showinfo("Success", f"Prompt saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def clear_all(self):
        self.input_text.delete("1.0", "end")
        self.output_text.delete("1.0", "end")
        self.suggestion_label.configure(text="")
        self.prompt_type_var.set(PromptType.CODE_GENERATION)
        self.language_var.set(Language.PYTHON)
        self.framework_var.set(Framework.NONE)
        self.experience_var.set("Intermediate")
        self.detail_level_var.set("Medium")
        self.include_code.deselect()
        self.include_constraints.deselect()
        self.include_examples.deselect()
        self.include_error_logs.deselect()
        self.include_context.deselect()
        self.include_format.deselect()


def main():
    app = PromptBuilderApp()
    app.mainloop()


if __name__ == "__main__":
    main()
