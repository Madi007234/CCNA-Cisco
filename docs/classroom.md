# Use CCNA Cisco in GitHub Classroom

For public self-study, follow the [student fork guide](student-workflow.md). Use a private classroom repository for private submissions.

1. Fork this repository or use it as the starting point for a classroom template. Separate private student repositories are preferable for class submissions.
2. The student puts device configurations into `submissions/student/` and writes the lab ID in `submissions/lab.txt`. A push or pull request that changes the submitted configuration files or the selected lab ID runs the grader.
3. To run it manually, open **Actions → Student configuration**, select the lab ID, and use a branch that contains the student's files.
4. Read the result in Summary or download the JSON score report. Missing required commands exit with code 1. Invalid inputs and unreadable files exit with code 2.

The same check runs locally:

```sh
python3 -m ccna grade router-dual-stack submissions/student --json result.json
```

The public rubric and reference configurations are meant for self-study. They are not an anti-cheating measure. For a graded assessment, use a distinct address plan and a rubric controlled by the instructor. Verify actual connectivity in Packet Tracer or an isolated teaching lab. Do not run student configurations on production equipment or commit credentials.

## Lab format

Each `lab.json` lists devices and their checks. The checker normalizes whitespace, case, and common interface name forms. Unsupported but valid alternative configurations may need human review.

| Key | Meaning |
| --- | --- |
| `id` | Check ID, unique within a device |
| `mode` | `global` or a mode such as `interface GigabitEthernet0/0` |
| `command` | Command without the IOS prompt |
| `points` | Integer weight from 1 to 100 |
| `hint` | Feedback for a missing or incorrect command |
| `before` | Optional command that must follow this one in the same mode |

Keep starter files in `starter` and reference configurations in `examples`. Each filename must match the device ID, including case.
