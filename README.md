# Smart Diary & Note Manager

A modular, password-protected command-line application built in Python for creating, managing, and searching personal notes securely. 

## Features
* **Authentication Barrier:** Restricts access via a localized password verification system.
* **Smart Password Validation:** Enforces a minimum length of 8 characters and mandates a mix of alphabetic and numeric/special characters upon setup.
* **Flexible Verbosity:** Offers a customizable user experience by allowing extra system confirmation messages to be toggled on or off at launch.
* **Note Management Engine:** * Create and dynamically append notes with automated text capitalization.
  * Real-time word count calculation displayed alongside note titles.
  * Global search by exact title or matching keywords.
* **Persistent Local Storage:** Automatically backs up and recovers data locally across sessions while maintaining data isolation.

## Project Structure
The logic is cleanly decoupled into specific subsystems and organized as follows:

```text
Smart Diary & Note Manager/
├── secret/
│   └── password                 # Secure local password storage (git-ignored)
├── tools/
│   ├── check_data_save.py       # Handles startup data recovery and parsing validation
│   ├── modify_password.py       # Manages credential creation, validation rules, and changes
│   └── notes_tools.py           # Core CRUD engine handling text utilities and search algorithms
├── .gitignore                   # Safe-keeping rules for private data exclusion
├── LICENSE                      # Project distribution permissions
├── main.py                      # Central application controller and user interface loop
├── notes.txt                    # Local text database for user diaries (git-ignored)
└── README.md                    # Project documentation
```

## Prerequisites
Python 3.10 or higher is required due to the utilization of structural pattern matching (match/case).

## How to Run
Clone the repository, navigate to the project root directory, and execute the main entry point:
```bash
python main.py