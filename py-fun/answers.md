## answers.md

```markdown
# Step 1 — Python Project Setup Answers

### 1. What is the project scaffold?
A project scaffold is the organized directory and file structure of a software project.  
It defines where source code, tests, documentation, and configuration files are stored.  
Example:
```

py-fun/
├── src/
├── tests/
├── docs/
├── makefile
├── requirements.txt
└── setup.py

````

---

### 2. What is a software build process?
The build process is the sequence of automated steps that transform source code into an executable or distributable artifact (for example, a `.tar.gz` or `.whl` file).  
It ensures that the software can be reliably recreated and distributed.

---

### 3. When does the build process start and end?
- **Starts** when the source code is ready for compilation or packaging.  
- **Ends** when a runnable or installable package (artifact) is created and verified (tests passed).

---

### 4. What are the steps and results of the build process?
Typical steps:
1. Install dependencies (`make install`)
2. Run unit tests (`make tests`)
3. Package source into an artifact (`make package`)

Result: a clean, versioned build artifact such as `py-fun-SNAPSHOT-0.1.0.tar`.

---

### 5. What is `make`?
`make` is a build automation tool that executes commands defined in a `makefile`.  
It allows you to define “targets” like `make install`, `make run`, `make tests`, and `make package`.

---

### 6. What is the purpose of `requirements.txt`? How is it used?
`requirements.txt` lists all Python package dependencies needed to run or build the project.  
You install them using:
```bash
pip install -r requirements.txt
````

---

### 7. What is a Build Server? What does it mean for Python?

A Build Server (like Jenkins, Travis CI, or GitHub Actions) is a system that automatically runs builds, tests, and packaging.
For Python, it ensures continuous integration (CI) — automatically testing and packaging every commit or merge.

---

### 8. What are Nightly Builds?

Nightly Builds are automated builds that run every night, ensuring that the latest version of the software still builds and passes tests.
They help detect integration issues early.

---

### 9. What are the differences between Scripts, Modules, Packages, and Libraries in Python?

| Term        | Description                                                                  |
| ----------- | ---------------------------------------------------------------------------- |
| **Script**  | A standalone Python file meant to be executed directly (e.g., `main.py`).    |
| **Module**  | A `.py` file containing reusable code (functions, classes).                  |
| **Package** | A directory with an `__init__.py` file that groups related modules together. |
| **Library** | A collection of modules and packages that provide reusable functionality.    |

---

### 10. What is `__init__.py` meant to be used for?

`__init__.py` marks a directory as a Python package and allows its modules to be imported.
It can also contain initialization code that runs when the package is imported.

---

```

---

**Where to place it:**
Save this file in your project root directory:
```

py-fun/
├── answers.md
├── main.py
├── src/
├── makefile
└── ...

```
