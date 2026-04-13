import { useState } from 'react'
import './App.css'

const PROMPT_TYPES = [
  { value: 'CODE_GENERATION', label: 'Code Generation' },
  { value: 'CODE_REVIEW', label: 'Code Review' },
  { value: 'DEBUGGING', label: 'Debugging' },
  { value: 'REFACTORING', label: 'Refactoring' },
  { value: 'DOCUMENTATION', label: 'Documentation' },
  { value: 'ARCHITECTURE', label: 'Architecture Design' },
  { value: 'TESTING', label: 'Testing' },
  { value: 'OPTIMIZATION', label: 'Performance Optimization' },
  { value: 'SECURITY', label: 'Security Review' },
]

const LANGUAGES = [
  'Python', 'JavaScript', 'TypeScript', 'Java', 'C#', 'C++', 
  'Go', 'Rust', 'Ruby', 'PHP', 'Swift', 'Kotlin', 'SQL', 
  'Bash/Shell', 'HTML/CSS', 'Other'
]

const FRAMEWORKS = [
  'None', 'Django', 'Flask', 'FastAPI', 'React', 'Vue.js',
  'Angular', 'Next.js', 'NestJS', 'Spring Boot', 'Laravel',
  'ASP.NET', 'Ruby on Rails', 'Express.js', 'Flutter', 
  'Svelte', '.NET', 'Other'
]

const EXPERIENCE_LEVELS = ['Beginner', 'Intermediate', 'Advanced', 'Expert']
const DETAIL_LEVELS = ['Brief', 'Medium', 'Detailed', 'Comprehensive']

const ADDITIONAL_OPTIONS = [
  { key: 'includeCode', label: 'Include Code Snippet' },
  { key: 'includeConstraints', label: 'Include Constraints' },
  { key: 'includeExamples', label: 'Include Examples' },
  { key: 'includeErrorLogs', label: 'Include Error Logs' },
  { key: 'includeContext', label: 'Project Context' },
  { key: 'includeFormat', label: 'Output Format' },
]

function App() {
  const [formData, setFormData] = useState({
    promptType: 'CODE_GENERATION',
    language: 'Python',
    framework: 'None',
    experience: 'Intermediate',
    detailLevel: 'Medium',
    userInput: '',
  })

  const [additionalOptions, setAdditionalOptions] = useState({
    includeCode: false,
    includeConstraints: false,
    includeExamples: false,
    includeErrorLogs: false,
    includeContext: false,
    includeFormat: true,
  })

  const [generatedPrompt, setGeneratedPrompt] = useState('')
  const [detectedChanges, setDetectedChanges] = useState([])

  const handleInputChange = (field, value) => {
    setFormData(prev => ({ ...prev, [field]: value }))
  }

  const handleOptionChange = (key) => {
    setAdditionalOptions(prev => ({ ...prev, [key]: !prev[key] }))
  }

  const detectPromptType = (text) => {
    const lowerText = text.toLowerCase()
    const keywords = {
      CODE_GENERATION: ['create', 'write', 'generate', 'build', 'implement', 'make', 'add function', 'new feature'],
      CODE_REVIEW: ['review', 'check', 'analyze', 'audit', 'assess', 'evaluate', 'look at'],
      DEBUGGING: ['debug', 'fix', 'error', 'bug', 'issue', 'not working', 'crash', 'exception', 'failed'],
      REFACTORING: ['refactor', 'restructure', 'reorganize', 'clean up', 'simplify'],
      DOCUMENTATION: ['document', 'docs', 'comment', 'explain', 'readme'],
      TESTING: ['test', 'unit test', 'integration test', 'test case', 'coverage', 'pytest', 'jest'],
      OPTIMIZATION: ['optimize', 'performance', 'speed', 'slow', 'efficient', 'memory'],
      SECURITY: ['security', 'vulnerability', 'hack', 'injection', 'xss', 'csrf', 'auth'],
      ARCHITECTURE: ['architecture', 'design', 'system design', 'microservice', 'scalable'],
    }

    for (const [type, words] of Object.entries(keywords)) {
      if (words.some(word => lowerText.includes(word))) {
        return type
      }
    }
    return 'CODE_GENERATION'
  }

  const detectLanguage = (text) => {
    const lowerText = text.toLowerCase()
    const patterns = {
      'Python': ['python', 'pandas', 'django', 'flask', 'fastapi', '.py'],
      'JavaScript': ['javascript', 'js', 'node', 'nodejs', 'npm', 'react', 'vue', 'angular', '.js'],
      'TypeScript': ['typescript', 'ts', '.ts', '.tsx'],
      'Java': ['java', 'spring', 'maven', 'gradle', '.java'],
      'C#': ['c#', 'csharp', '.net', 'dotnet', 'asp.net'],
      'C++': ['c++', 'cpp', '.cpp'],
      'Go': ['golang', ' go ', '.go'],
      'Rust': ['rust', '.rs'],
      'Ruby': ['ruby', 'rails', '.rb'],
      'PHP': ['php', 'laravel', '.php'],
      'Swift': ['swift', 'ios', 'xcode', '.swift'],
      'Kotlin': ['kotlin', 'android', '.kt'],
      'SQL': ['sql', 'mysql', 'postgresql', 'postgres', 'mongodb', 'database'],
      'Bash/Shell': ['bash', 'shell', 'sh', 'zsh', 'script', 'cli'],
      'HTML/CSS': ['html', 'css', 'sass', 'tailwind', 'bootstrap'],
    }

    for (const [lang, keywords] of Object.entries(patterns)) {
      if (keywords.some(kw => lowerText.includes(kw))) {
        return lang
      }
    }
    return 'Python'
  }

  const detectFramework = (text) => {
    const lowerText = text.toLowerCase()
    const patterns = {
      'Django': ['django'],
      'Flask': ['flask'],
      'FastAPI': ['fastapi'],
      'React': ['react', 'reactjs'],
      'Next.js': ['nextjs', 'next.js'],
      'Vue.js': ['vue', 'vuejs'],
      'Angular': ['angular'],
      'NestJS': ['nestjs'],
      'Express.js': ['express'],
      'Spring Boot': ['spring', 'spring boot'],
      'Laravel': ['laravel'],
      'Flutter': ['flutter'],
      'Ruby on Rails': ['rails', 'ruby on rails'],
      '.NET': ['asp.net', '.net core', 'dotnet'],
    }

    for (const [fw, keywords] of Object.entries(patterns)) {
      if (keywords.some(kw => lowerText.includes(kw))) {
        return fw
      }
    }
    return 'None'
  }

  const smartAnalyze = () => {
    if (!formData.userInput.trim()) return

    const changes = []
    const detectedType = detectPromptType(formData.userInput)
    const detectedLang = detectLanguage(formData.userInput)
    const detectedFw = detectFramework(formData.userInput)

    if (detectedType !== formData.promptType) {
      handleInputChange('promptType', detectedType)
      const typeLabel = PROMPT_TYPES.find(t => t.value === detectedType)?.label
      changes.push(`Prompt Type: ${typeLabel}`)
    }

    if (detectedLang !== formData.language) {
      handleInputChange('language', detectedLang)
      changes.push(`Language: ${detectedLang}`)
    }

    if (detectedFw !== formData.framework) {
      handleInputChange('framework', detectedFw)
      if (detectedFw !== 'None') {
        changes.push(`Framework: ${detectedFw}`)
      }
    }

    const hasErrorContext = ['debug', 'fix', 'error', 'bug', 'issue', 'not working', 'crash'].some(
      kw => formData.userInput.toLowerCase().includes(kw)
    )
    if (hasErrorContext && !additionalOptions.includeErrorLogs) {
      setAdditionalOptions(prev => ({ ...prev, includeErrorLogs: true }))
      changes.push('Enabled Error Logs context')
    }

    setDetectedChanges(changes.length > 0 ? changes : ['No specific patterns detected'])
    setTimeout(() => setDetectedChanges([]), 5000)
  }

  const generatePrompt = () => {
    if (!formData.userInput.trim()) {
      alert('Please enter what you want to do!')
      return
    }

    const sections = []

    sections.push(buildSystemSection())
    sections.push(buildContextSection())
    sections.push(buildTaskSection())
    
    if (additionalOptions.includeCode) sections.push(buildCodeSection())
    if (additionalOptions.includeErrorLogs) sections.push(buildErrorSection())
    if (additionalOptions.includeConstraints) sections.push(buildConstraintsSection())
    if (additionalOptions.includeExamples) sections.push(buildExamplesSection())
    if (additionalOptions.includeContext) sections.push(buildProjectContextSection())
    if (additionalOptions.includeFormat) sections.push(buildFormatSection())
    
    sections.push(buildClosingSection())

    setGeneratedPrompt(sections.filter(Boolean).join('\n\n'))
  }

  const buildSystemSection = () => {
    const roles = {
      CODE_GENERATION: `You are an expert ${formData.language} software engineer with deep knowledge of design patterns, clean code principles, and industry best practices.`,
      CODE_REVIEW: `You are a senior ${formData.language} code reviewer with expertise in code quality, security, performance, and maintainability.`,
      DEBUGGING: `You are a ${formData.language} debugging expert with strong problem-solving skills. You excel at identifying root causes of issues.`,
      REFACTORING: `You are a ${formData.language} refactoring specialist focused on improving code quality while maintaining functionality.`,
      DOCUMENTATION: `You are a technical writer specializing in ${formData.language} documentation.`,
      ARCHITECTURE: `You are a software architect with deep expertise in ${formData.language} system design and modern architectural approaches.`,
      TESTING: `You are a QA engineer specializing in ${formData.language} testing with extensive TDD experience.`,
      OPTIMIZATION: `You are a performance engineer with deep ${formData.language} optimization experience.`,
      SECURITY: `You are a security expert specializing in ${formData.language} application security.`
    }

    let role = roles[formData.promptType] || roles.CODE_GENERATION
    if (formData.framework !== 'None') {
      role += ` You have specific experience with ${formData.framework}.`
    }

    return `<SYSTEM>\n${role}\n</SYSTEM>`
  }

  const buildContextSection = () => {
    const detailDescriptions = {
      Brief: 'Concise answer with essential information only',
      Medium: 'Balanced response with key details and brief explanations',
      Detailed: 'Thorough response with comprehensive explanations',
      Comprehensive: 'In-depth response covering all aspects, edge cases, and best practices'
    }

    return `<CONTEXT>
- Programming Language: ${formData.language}
- Framework/Library: ${formData.framework === 'None' ? 'Standard library only' : formData.framework}
- Target Developer Level: ${formData.experience}
- Response Detail Level: ${formData.detailLevel}
- Response Style: ${detailDescriptions[formData.detailLevel]}
</CONTEXT>`
  }

  const buildTaskSection = () => {
    const actions = {
      CODE_GENERATION: `Write ${formData.userInput}`,
      CODE_REVIEW: `Review ${formData.userInput}`,
      DEBUGGING: `Help me debug ${formData.userInput}`,
      REFACTORING: `Refactor ${formData.userInput}`,
      DOCUMENTATION: `Create documentation for ${formData.userInput}`,
      ARCHITECTURE: `Design the architecture for ${formData.userInput}`,
      TESTING: `Write comprehensive tests for ${formData.userInput}`,
      OPTIMIZATION: `Optimize ${formData.userInput}`,
      SECURITY: `Review the security of ${formData.userInput}`
    }

    const requirements = {
      CODE_GENERATION: [
        'Follows language-specific idioms and best practices',
        'Includes proper error handling and edge case management',
        'Is efficient, maintainable, and well-structured'
      ],
      CODE_REVIEW: [
        'Identifies bugs, security issues, and potential problems',
        'Evaluates code quality, readability, and maintainability',
        'Suggests specific improvements with explanations'
      ],
      DEBUGGING: [
        'Identifies the root cause of the issue',
        'Explains why the issue occurs',
        'Provides working solution with explanation'
      ],
      REFACTORING: [
        'Improves code readability and maintainability',
        'Preserves existing functionality',
        'Follows SOLID principles'
      ],
      DOCUMENTATION: [
        'Is clear, concise, and comprehensive',
        'Includes usage examples and code snippets',
        'Documents all parameters and return values'
      ],
      ARCHITECTURE: [
        'Is scalable and can handle growth',
        'Follows separation of concerns',
        'Considers maintainability and testability'
      ],
      TESTING: [
        'Covers both happy path and edge cases',
        'Follows testing best practices (AAA pattern)',
        'Includes both unit and integration tests'
      ],
      OPTIMIZATION: [
        'Improves performance metrics significantly',
        'Maintains code readability',
        'Includes before/after comparisons'
      ],
      SECURITY: [
        'Identifies potential vulnerabilities',
        'Provides specific mitigation strategies',
        'Follows secure coding best practices'
      ]
    }

    return `<TASK>
Task: ${actions[formData.promptType]}

Requirements:
${requirements[formData.promptType].map(r => `- ${r}`).join('\n')}
</TASK>`
  }

  const buildCodeSection = () => {
    return `<CODE>
Please provide your code here:

\`\`\`
# Paste your code here
\`\`\`
</CODE>`
  }

  const buildErrorSection = () => {
    return `<ERROR_LOGS>
Paste any error messages, stack traces, or logs here:

\`\`\`
# Paste error logs here
\`\`\`
</ERROR_LOGS>`
  }

  const buildConstraintsSection = () => {
    const base = [
      'Must be production-ready (no TODO placeholders)',
      'Follows the project\'s coding standards',
      'Is backward compatible where applicable'
    ]
    return `<CONSTRAINTS>\n${base.map(c => `- ${c}`).join('\n')}\n</CONSTRAINTS>`
  }

  const buildExamplesSection = () => {
    return `<EXAMPLES>
Include practical examples:

Example 1 (Expected Input/Output):
\`\`\`
# Example here
\`\`\`

Example 2 (Edge Case):
\`\`\`
# Edge case example
\`\`\`
</EXAMPLES>`
  }

  const buildProjectContextSection = () => {
    return `<PROJECT_CONTEXT>
Provide information about your project:

- Project Type: [WEB_APP | MOBILE_APP | CLI_TOOL | API_SERVICE | LIBRARY]
- Architecture Style: [MONOLITHIC | MICROSERVICE | SERVERLESS]
- Database: [POSTGRESQL | MONGODB | MYSQL | REDIS | NONE]
- Deployment: [AWS | GCP | AZURE | DOCKER | KUBERNETES | LOCAL]
- Other Dependencies: [List significant libraries]
</PROJECT_CONTEXT>`
  }

  const buildFormatSection = () => {
    const formats = {
      CODE_GENERATION: `<OUTPUT_FORMAT>
1. Complete Code Solution
2. Explanation of the approach
3. Usage Example
4. Testing Instructions
</OUTPUT_FORMAT>`,
      CODE_REVIEW: `<OUTPUT_FORMAT>
1. Summary of findings
2. Critical Issues [HIGH]
3. Major Issues [SHOULD FIX]
4. Minor Issues [NICE TO HAVE]
5. Positive Aspects
</OUTPUT_FORMAT>`,
      DEBUGGING: `<OUTPUT_FORMAT>
1. Root Cause Analysis
2. Fixed Code
3. Verification Steps
4. Prevention Tips
</OUTPUT_FORMAT>`,
      REFACTORING: `<OUTPUT_FORMAT>
1. Current Issues
2. Proposed Changes
3. Benefits
4. Potential Risks
</OUTPUT_FORMAT>`,
      DOCUMENTATION: `<OUTPUT_FORMAT>
1. Overview
2. API Reference
3. Usage Examples
4. Notes
</OUTPUT_FORMAT>`,
      ARCHITECTURE: `<OUTPUT_FORMAT>
1. Architecture Diagram
2. Component Breakdown
3. Data Flow
4. Tech Stack Recommendations
5. Pros/Cons
</OUTPUT_FORMAT>`,
      TESTING: `<OUTPUT_FORMAT>
1. Test Cases List
2. Test Implementation
3. Coverage Analysis
4. Edge Cases
</OUTPUT_FORMAT>`,
      OPTIMIZATION: `<OUTPUT_FORMAT>
1. Current Performance
2. Bottlenecks Identified
3. Optimized Solution
4. Performance After
5. Tradeoffs
</OUTPUT_FORMAT>`,
      SECURITY: `<OUTPUT_FORMAT>
1. Security Assessment
2. Vulnerabilities Found
3. Risk Analysis
4. Mitigation Strategies
5. Best Practices
</OUTPUT_FORMAT>`
    }
    return formats[formData.promptType]
  }

  const buildClosingSection = () => {
    const base = [
      'Think step by step before providing your response',
      'Ask clarifying questions if requirements are ambiguous',
      'Provide working, production-ready code/solutions'
    ]

    if (formData.detailLevel === 'Detailed' || formData.detailLevel === 'Comprehensive') {
      base.push('Consider edge cases and error conditions')
      base.push('Suggest alternative approaches where applicable')
    }

    if (formData.detailLevel === 'Comprehensive') {
      base.push('Include references to documentation')
      base.push('Mention common pitfalls to avoid')
    }

    return `<INSTRUCTIONS>\n${base.map(i => `- ${i}`).join('\n')}\n</INSTRUCTIONS>`
  }

  const copyToClipboard = () => {
    if (generatedPrompt) {
      navigator.clipboard.writeText(generatedPrompt)
      alert('Prompt copied to clipboard!')
    }
  }

  const saveToFile = () => {
    if (generatedPrompt) {
      const blob = new Blob([generatedPrompt], { type: 'text/plain' })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = 'generated-prompt.txt'
      a.click()
      URL.revokeObjectURL(url)
    }
  }

  const clearAll = () => {
    setFormData({
      promptType: 'CODE_GENERATION',
      language: 'Python',
      framework: 'None',
      experience: 'Intermediate',
      detailLevel: 'Medium',
      userInput: '',
    })
    setAdditionalOptions({
      includeCode: false,
      includeConstraints: false,
      includeExamples: false,
      includeErrorLogs: false,
      includeContext: false,
      includeFormat: true,
    })
    setGeneratedPrompt('')
    setDetectedChanges([])
  }

  return (
    <div className="app">
      <header className="header">
        <h1>DevPrompt - AI Prompt Builder</h1>
        <p>Convert your ideas into detailed prompts for AI models</p>
      </header>

      <main className="main-container">
        <section className="input-section">
          <h2>Input</h2>

          <div className="form-group">
            <label>Prompt Type</label>
            <select 
              value={formData.promptType}
              onChange={(e) => handleInputChange('promptType', e.target.value)}
            >
              {PROMPT_TYPES.map(type => (
                <option key={type.value} value={type.value}>{type.label}</option>
              ))}
            </select>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Language</label>
              <select 
                value={formData.language}
                onChange={(e) => handleInputChange('language', e.target.value)}
              >
                {LANGUAGES.map(lang => (
                  <option key={lang} value={lang}>{lang}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>Framework</label>
              <select 
                value={formData.framework}
                onChange={(e) => handleInputChange('framework', e.target.value)}
              >
                {FRAMEWORKS.map(fw => (
                  <option key={fw} value={fw}>{fw}</option>
                ))}
              </select>
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Experience Level</label>
              <select 
                value={formData.experience}
                onChange={(e) => handleInputChange('experience', e.target.value)}
              >
                {EXPERIENCE_LEVELS.map(level => (
                  <option key={level} value={level}>{level}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>Detail Level</label>
              <select 
                value={formData.detailLevel}
                onChange={(e) => handleInputChange('detailLevel', e.target.value)}
              >
                {DETAIL_LEVELS.map(level => (
                  <option key={level} value={level}>{level}</option>
                ))}
              </select>
            </div>
          </div>

          <div className="form-group">
            <label>Additional Context</label>
            <div className="checkbox-grid">
              {ADDITIONAL_OPTIONS.map(opt => (
                <label key={opt.key} className="checkbox-label">
                  <input
                    type="checkbox"
                    checked={additionalOptions[opt.key]}
                    onChange={() => handleOptionChange(opt.key)}
                  />
                  <span>{opt.label}</span>
                </label>
              ))}
            </div>
          </div>

          <div className="form-group">
            <label>Describe what you want</label>
            <textarea
              value={formData.userInput}
              onChange={(e) => handleInputChange('userInput', e.target.value)}
              placeholder="e.g., create a REST API for user authentication with JWT tokens"
              rows={4}
            />
          </div>

          {detectedChanges.length > 0 && (
            <div className="detection-alert">
              <strong>Detected:</strong> {detectedChanges.join(', ')}
            </div>
          )}

          <div className="button-group">
            <button className="btn btn-primary" onClick={generatePrompt}>
              Generate Prompt
            </button>
            <button className="btn btn-secondary" onClick={smartAnalyze}>
              Smart Analyze
            </button>
            <button className="btn btn-outline" onClick={clearAll}>
              Clear
            </button>
          </div>
        </section>

        <section className="output-section">
          <h2>Generated Prompt</h2>
          <textarea
            className="output-textarea"
            value={generatedPrompt}
            readOnly
            placeholder="Your generated prompt will appear here..."
          />
          <div className="button-group">
            <button 
              className="btn btn-success" 
              onClick={copyToClipboard}
              disabled={!generatedPrompt}
            >
              Copy to Clipboard
            </button>
            <button 
              className="btn btn-success" 
              onClick={saveToFile}
              disabled={!generatedPrompt}
            >
              Save to File
            </button>
          </div>
        </section>
      </main>
    </div>
  )
}

export default App
