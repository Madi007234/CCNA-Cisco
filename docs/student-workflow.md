# Work through the labs

Start in the [curriculum](../course/README.md) and choose a task in **Due**. You do not need a fork to read the lessons, use the browser practice tools, or download Packet Tracer starters. Fork the repository to save your own lab work and run the same checks on GitHub.

Use a fork for personal practice. It has its own branches, submissions, and Actions runs. You do not need write access to the course repository.

## Match your topic to a lab

| If you just studied | Do this next | Collect this evidence |
| --- | --- | --- |
| IP addressing and default gateways | [Dual-stack router](../labs/router-dual-stack/README.md) | Interface state plus an IPv4 and IPv6 ping between the two LANs |
| VLANs and trunks | [VLAN and EtherChannel](../labs/vlan-etherchannel/README.md) | Access VLAN membership, trunk allowance, and bundled links |
| Routing and OSPF | [OSPF and default routes](../labs/ospf-static-default/README.md) | A neighbor state, installed remote route, and end-to-end test |
| ACLs | [IPv4 access control](../labs/ipv4-acl/README.md) | One expected permit and one expected deny from the lab |

Follow the curriculum for the reading order or use [mixed practice](https://madi007234.github.io/CCNA-Cisco/) to spot weak areas first. Each quiz round lets you review or retry only the questions you missed.

## 1. Make a copy

1. Open the [course repository](https://github.com/Madi007234/CCNA-Cisco) and select **Fork**.
2. Choose your account. Clear **Copy the main branch only** if you also want every `book/` and `task/` branch. Keep it selected for the simplest start.
3. Clone your fork and create a work branch. Replace `YOUR-USERNAME` with your GitHub username.

```sh
git clone https://github.com/YOUR-USERNAME/CCNA-Cisco.git
cd CCNA-Cisco
git switch -c work/router-dual-stack
```

Install Python 3.10 or newer. The checker does not require third-party Python packages. For JavaScript examples install Node.js 22 or newer. For the simulator, follow the [Packet Tracer setup guide](packet-tracer.md).

## 2. Complete your first lab

Read [Dual-stack router interfaces](../labs/router-dual-stack/README.md), then use Packet Tracer or the practice console.

**Windows PowerShell**

```powershell
py -3 -m ccna console router-dual-stack R1 --output submissions/student
py -3 -m ccna grade router-dual-stack submissions/student --json result.json
```

**Linux and macOS**

```sh
python3 -m ccna console router-dual-stack R1 --output submissions/student
python3 -m ccna grade router-dual-stack submissions/student --json result.json
```

Enter IOS commands in the console, use `:grade` for feedback, then `:save` and `:quit`. The grade command runs after you exit the console. If you work in Packet Tracer instead, export the device configuration as UTF-8 to `submissions/student/R1.cfg`. For a new JSON report choose a new filename or remove the old report first.

The checker validates configuration text. Use Packet Tracer for live traffic checks and to open a [downloadable PKA](../labs/packet-tracer/README.md). A PKA file is not a checker submission.

## 3. Run the same check on GitHub

1. In your fork, open **Actions** and enable workflows if GitHub prompts you.
2. Put the assignment ID in `submissions/lab.txt` and the named device files in `submissions/student/`. For the first lab, the ID is already `router-dual-stack`.
3. Commit and push to your fork:

```sh
git add submissions/lab.txt submissions/student/R1.cfg
git commit -m "Complete dual-stack router lab"
git push -u origin work/router-dual-stack
```

Open **Actions > Student configuration** in your fork. The run summary shows the score and which checks need work. The `ccna-score` artifact contains the JSON result when grading reached the scoring stage. You can also use **Run workflow** and select the branch and lab. For self-study, keep any pull request in your own fork.

> A fork of this public repository is public. Do not commit real passwords, private network configs, student data, or work that your instructor asks you to submit privately. For private grading, follow the [classroom guide](classroom.md).

## Get another task branch later

If you copied only `main`, fetch a branch from the course repository without changing your current work:

```sh
git remote add upstream https://github.com/Madi007234/CCNA-Cisco.git
git fetch upstream
git switch --create work/lab5 upstream/task/packet-tracer-lab5
```

Add `upstream` only once. Use the [branch index](branches.md) to pick any other task or book. If you already copied the task branch into your fork, use `origin/task/packet-tracer-lab5` instead.
