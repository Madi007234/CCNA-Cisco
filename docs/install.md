# Install the offline checker

The checker runs without a network, once installed. It includes six configuration grading labs, the practice console, and 18 command-line quizzes. It does not include Cisco Packet Tracer, the full course, or the browser question bank.

## Python package

Download the wheel and its SHA-256 checksum from the [v1.0.0 release](https://github.com/Madi007234/CCNA-Cisco/releases/tag/v1.0.0). Use Python 3.10 or newer. Run the commands from the directory where you downloaded the wheel.

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ccna_cisco_study-1.0.0-py3-none-any.whl
.\.venv\Scripts\python.exe -m ccna list
```

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ccna_cisco_study-1.0.0-py3-none-any.whl
.venv/bin/python -m ccna list
```

The list should include `router-dual-stack`. To inspect a configuration, replace `list` with `grade router-dual-stack submissions`. The checker expects a directory with IOS text files named for the devices in the lab.

## Docker package

The [GitHub container package](https://github.com/Madi007234/CCNA-Cisco/pkgs/container/ccna-cisco) supplies the same checker. It uses Linux containers on AMD64 and ARM64, including Docker Desktop on Windows and macOS.

```sh
docker pull ghcr.io/madi007234/ccna-cisco:1.0.0
docker run --rm --network none --read-only ghcr.io/madi007234/ccna-cisco:1.0.0 list
```

Use the [student lab guide](student-workflow.md) if you need the course files or want to save work in a fork.
