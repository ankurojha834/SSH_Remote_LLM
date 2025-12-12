# 🧠 Remote Windows Agent

An AI-powered command-line tool that translates natural language instructions into Windows CMD commands and executes them remotely via SSH.

## ⚠️ Security Warning

**READ THIS BEFORE USING:**

This tool executes commands on remote systems based on AI-generated output. While it includes safety measures, **it is NOT foolproof**. Use only in:
- ✅ Isolated test environments
- ✅ Development VMs
- ✅ Systems where data loss is acceptable

**NEVER use on:**
- ❌ Production systems
- ❌ Systems with sensitive data
- ❌ Shared infrastructure
- ❌ Systems you don't own

## 🌟 Features

- **Natural Language Processing**: Convert plain English to Windows CMD commands
- **SSH Remote Execution**: Execute commands on Windows machines via SSH
- **Safety Checks**: Multi-layer protection against dangerous commands
- **Command Logging**: Full audit trail of all executed commands
- **Whitelist Mode**: Optional strict mode allowing only pre-approved commands
- **User Confirmation**: Manual approval required before execution
- **Real-time Feedback**: See generated commands before execution

## 📋 Prerequisites

### System Requirements
- Python 3.8+
- Windows target machine with OpenSSH Server enabled
- Network connectivity between client and target

### Python Packages
```bash
pip install langchain-mistralai python-dotenv paramiko
```

### API Access
- Mistral AI API key (get from [console.mistral.ai](https://console.mistral.ai))

## 🚀 Installation

1. **Clone or download the project**
```bash
git clone <your-repo-url>
cd remote-windows-agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Create `.env` file** in project root:
```env
# Mistral AI API Key
API_KEY=your_mistral_api_key_here

# SSH Connection Details
SSH_HOST=192.168.1.100
SSH_USER=your_username
SSH_PASSWORD=your_password

# OR use SSH key (more secure)
# SSH_KEY_PATH=/path/to/your/private/key
```

4. **Enable SSH on Windows target** (if not already enabled):
```powershell
# Run in PowerShell as Administrator
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType 'Automatic'
```

## 🎯 Usage

### Basic Usage

```bash
python l.py
```

### Example Session

```
🧠 Remote Windows Agent Started (Enhanced Safety Mode)
============================================================
Logging to: agent_commands.log
Type 'exit' or 'quit' to stop

👉 Your instruction: check internet connection

💭 Generating command...
📝 Generated command:
   ping 8.8.8.8 -n 4

✅ Safety check passed

Execute this command? (y/n): y
🖥️  Executing...
✅ SUCCESS:
Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=14ms TTL=118
...

👉 Your instruction: show wifi networks

💭 Generating command...
📝 Generated command:
   netsh wlan show networks

✅ Safety check passed

Execute this command? (y/n): y
🖥️  Executing...
✅ SUCCESS:
SSID 1 : MyWiFi
    Network type : Infrastructure
    Authentication : WPA2-Personal
...
```

### Example Commands

| Natural Language | Generated CMD |
|-----------------|---------------|
| "check internet" | `ping 8.8.8.8 -n 1` |
| "list files" | `dir` |
| "show wifi name" | `netsh wlan show interfaces` |
| "system information" | `systeminfo` |
| "current user" | `whoami` |
| "disk space" | `wmic logicaldisk get size,freespace,caption` |

## 🛡️ Safety Features

### 1. Multi-Layer Protection

**Blacklist Filter** - Blocks dangerous patterns:
- Destructive commands: `format`, `del /s`, `rm -rf`
- System operations: `shutdown`, `restart`
- Registry modifications: `reg delete`
- User management: `net user delete`
- PowerShell attacks: `Invoke-Expression`, encoded commands
- Network attacks: `nmap`, `netcat`

**Command Analysis**:
- Length limits (anti-obfuscation)
- Chain detection (excessive `&&`, `||`)
- Pattern matching with regex

**User Confirmation**:
- Manual approval required for every command
- Command preview before execution

### 2. Whitelist Mode (Maximum Security)

Enable in code:
```python
USE_WHITELIST = True
```

Only allows pre-approved read-only commands:
- System info: `systeminfo`, `hostname`, `whoami`
- Network info: `ipconfig`, `ping`, `netstat`
- File listing: `dir`, `tree`, `type`
- Process info: `tasklist`

### 3. Comprehensive Logging

All activity logged to `agent_commands.log`:
```
2024-12-12 10:30:15 - INFO - LLM generated command for 'check internet': ping 8.8.8.8 -n 1
2024-12-12 10:30:18 - INFO - Executed: ping 8.8.8.8 -n 1 | Exit Code: 0
2024-12-12 10:31:22 - WARNING - BLOCKED dangerous command: format C:
```

## ⚙️ Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `API_KEY` | ✅ | Mistral AI API key |
| `SSH_HOST` | ✅ | Target Windows machine IP/hostname |
| `SSH_USER` | ✅ | SSH username |
| `SSH_PASSWORD` | ⚠️ | SSH password (use key instead) |
| `SSH_KEY_PATH` | ⚠️ | Path to SSH private key (preferred) |


🏗️ Architecture
Technology Stack

LangChain Framework: Orchestrates LLM interactions and prompt management
Mistral AI (mistral-large-latest): Large language model for command generation
Paramiko: SSH protocol implementation for remote execution
Python-dotenv: Secure environment variable management

How It Works
┌─────────────────┐
│  User Input     │ "check internet connection"
│  (Natural Lang) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   LangChain     │ Prompt Engineering
│  + Mistral AI   │ ────────────────────┐
└────────┬────────┘                     │
         │                               │
         ▼                               │
┌─────────────────┐                     │
│ Generated CMD   │ ping 8.8.8.8 -n 1   │ LLM generates
└────────┬────────┘                     │ Windows CMD command
         │                               │
         ▼                               │
┌─────────────────┐                     │
│ Safety Checks   │ ✓ Whitelist Check   │
│                 │ ✓ Blacklist Filter  │
│                 │ ✓ Pattern Analysis  │
└────────┬────────┘                     │
         │                               │
         ▼                               │
┌─────────────────┐                     │
│ User Confirms   │ Execute? (y/n)      │
└────────┬────────┘                     │
         │                               │
         ▼                               │
┌─────────────────┐                     │
│  SSH (Paramiko) │ ─────────────────── ┘
│  Remote Execute │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Command Log   │ agent_commands.log
│  + User Output  │ ✅ SUCCESS: [result]
└─────────────────┘
LangChain Integration
The tool leverages LangChain's capabilities for:

Model Abstraction: Easy switching between LLM providers

pythonllm = ChatMistralAI(
    api_key=API_KEY,
    model="mistral-large-latest",
    temperature=0,  # Deterministic output
)

Prompt Management: Structured prompts with examples

pythonprompt = f"""Convert the following user request into a Windows CMD command.
Requirements:
- Output ONLY the raw command
- Use standard Windows CMD syntax
...
User request: {user_input}"""

response = llm.invoke(prompt)

Response Processing: Clean extraction of generated commands

pythoncmd = response.content.strip()
# Post-processing to remove markdown, backticks, etc.
Why LangChain?
FeatureBenefitAbstractionSwap Mistral for OpenAI/Claude with minimal code changesPrompt TemplatesReusable, maintainable prompt patternsStreamingCan add streaming responses for long outputsMemoryCan add conversation history (future enhancement)ToolsExtensible for function calling (future enhancement)

